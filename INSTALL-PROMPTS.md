# 安装与启动提示词

## WorkBuddy：直接从 GitHub 安装

将下面整段发给 WorkBuddy。由它拉取仓库并安装本地技能，无需你先下载 ZIP。

```text
请直接从这个公开 GitHub 仓库安装品牌视频制作技能：
https://github.com/thorpjia-cloud/brand-video-workflow

1. 通过 git clone 或 GitHub 下载获取 main 分支。仓库公开，读取无需 GitHub 登录或 Token。
2. 读取 README.md，安装 main 分支下 workbuddy/brand-video-workflow 整个目录，保留 SKILL.md、references 和 templates。不要安装 Codex 版或把整个仓库当成一个技能。
3. 检查当前 WorkBuddy 实际识别的本地技能目录。通常为 macOS 的 ~/.workbuddy/skills/，Windows 的 %USERPROFILE%\.workbuddy\skills\；以当前客户端配置与已有技能位置为准。若存在同名版本，先检查差异，备份到技能扫描目录之外再更新，避免重复副本。
4. 安装后读回 SKILL.md、references/stage-1-brief.md 和 templates/project-state.md，核对文件完整性；再检查客户端是否已发现并启用该技能。需要新建会话或重载时告诉我，不能把复制成功当作已加载。若当前版本不支持目录安装，请说明具体阻塞，不要自行改成让我手动下载 ZIP。
5. 报告安装路径、仓库提交版本和加载结果。成功加载后，使用该技能从第一步 Marketing Brief 开始；缺少产品资料时再问我。

保持工作流的字段和信息密度。创意选定后再写脚本，脚本确认后做分镜，静帧确认后生成视频；已有确认持续有效。
```

本地目录安装不同于客户端的“搜索市场并安装”功能。当前 Mac 已存在 `~/.workbuddy/skills/` 及多个技能；另一台机器仍应验证实际目录和加载状态。此仓库的安装指令尚未在目标 WorkBuddy 会话中完整执行。

## Codex

```text
请从这个仓库的 codex/brand-video-workflow 安装品牌视频制作 Skill，或解压附件中的 brand-video-workflow-codex-v1.0.2.zip。

先检查当前客户端的 Skill 目录和是否已有同名版本；保留完整目录结构，按当前版本支持的方式安装，避免重复副本。确认 Skill 已可发现，且能读取 references/stage-1-brief.md。

然后使用 $brand-video-workflow，读取我提供的产品资料，从第一步 Marketing Brief 开始。保留规定字段与信息密度，在创意选择、脚本和静帧确认节点等我决定。

产品资料：[链接、附件或介绍]
视频目标：[目标；尚不明确时请先提出建议]
```

仓库公开，读取和下载无需 GitHub 登录。ZIP 保留作可选离线分发。
