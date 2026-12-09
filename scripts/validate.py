"""Validate distributable skill files; not a runtime dependency of either skill."""
from pathlib import Path, PurePosixPath
import hashlib
import re
import tempfile
import zipfile

import yaml

ROOT = Path(__file__).resolve().parents[1]
SLUG = "brand-video-workflow"
VERSION = "1.0.3"
RESERVED = {"CON", "PRN", "AUX", "NUL"} | {
    f"{prefix}{number}" for prefix in ("COM", "LPT") for number in range(1, 10)
}


def verify_path(relative):
    for part in PurePosixPath(relative).parts:
        assert part not in (".", ".."), relative
        assert not re.search(r'[<>:"\\|?*\x00-\x1f]', part), relative
        assert not part.endswith((" ", ".")), relative
        assert part.split(".")[0].upper() not in RESERVED, relative
    assert len(relative) < 180, relative


def verify_skill(client):
    directory = ROOT / client / SLUG
    files = {p.relative_to(directory).as_posix(): p for p in directory.rglob("*") if p.is_file()}
    assert len({name.casefold() for name in files}) == len(files), "Case-insensitive collision"
    assert not any(p.is_symlink() for p in directory.rglob("*")), "Symlink in package"
    for relative, path in files.items():
        verify_path(relative)
        assert path.suffix in (".md", ".yaml"), relative
        data = path.read_bytes()
        text = data.decode("utf-8")
        assert not data.startswith(b"\xef\xbb\xbf") and b"\r" not in data, relative
        assert not re.search(r"/Users/|/private/|[A-Za-z]:\\|spaceId=|projectId=|wxid_", text), relative
        targets = re.findall(r"\]\(([^)]+)\)", text)
        targets += re.findall(r"@((?:references|templates)/[^\s）`]+\.md)\b", text)
        for target in targets:
            target = target.strip("<>")
            if target.startswith(("https://", "http://", "#")):
                continue
            resolved = (path.parent / target).resolve()
            assert resolved.is_relative_to(directory.resolve()), (relative, target)
            assert resolved.is_file(), (relative, target)
            exact = resolved.relative_to(directory.resolve()).as_posix()
            assert exact in files, ("Case mismatch", relative, target)
    header = yaml.safe_load(files["SKILL.md"].read_text(encoding="utf-8").split("---", 2)[1])
    required = ["name", "description"]
    if client == "workbuddy":
        required += ["display_name", "display_name_en", "description_zh", "description_en", "version", "author"]
        assert "agents/openai.yaml" not in files
    else:
        assert set(header) <= {"name", "description", "metadata", "license", "compatibility", "allowed-tools"}
        ui = yaml.safe_load(files["agents/openai.yaml"].read_text(encoding="utf-8"))
        assert "$" + SLUG in ui["interface"]["default_prompt"]
    assert all(isinstance(header.get(k), str) and header[k] for k in required)
    assert header["name"] == SLUG
    archive = ROOT / "dist" / f"{SLUG}-{client}-v{VERSION}.zip"
    with zipfile.ZipFile(archive) as packed:
        assert packed.testzip() is None
        assert len(packed.namelist()) == len(files)
        for name in packed.namelist():
            verify_path(name)
            assert name.startswith(SLUG + "/"), name
            relative = name[len(SLUG) + 1:]
            assert packed.read(name) == files[relative].read_bytes(), relative
        with tempfile.TemporaryDirectory(prefix="skill-check-") as temp:
            packed.extractall(temp)
            for relative, path in files.items():
                assert (Path(temp) / SLUG / relative).read_bytes() == path.read_bytes()
    print(f"PASS {client}: {len(files)} files, metadata, references, Windows-safe paths, UTF-8 and ZIP round-trip")
    return files


codex = verify_skill("codex")
workbuddy = verify_skill("workbuddy")
for name in codex:
    if name.startswith("references/"):
        assert codex[name].read_bytes() == workbuddy[name].read_bytes(), name
assert codex["assets/project-state.md"].read_bytes() == workbuddy["templates/project-state.md"].read_bytes()
for line in (ROOT / "dist" / "SHA256SUMS.sha256").read_text(encoding="utf-8").splitlines():
    digest, name = line.split(maxsplit=1)
    assert hashlib.sha256((ROOT / "dist" / name).read_bytes()).hexdigest() == digest
print("PASS shared content and distribution checksums")
