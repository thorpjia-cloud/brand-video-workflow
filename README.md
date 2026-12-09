# 品牌视频制作｜工作流

基于科颜氏「一罐冬日街区」案例确定的五阶段、十步骤，保留每步的完整字段、信息密度和确认节点。默认逐步引导：一次只完成当前一步，展示成果后等待用户确认或修改，再进入下一步。提供独立的 **WorkBuddy 版**与 **Codex 版**，两版共用相同的阶段规范和案例内容。

[仓库二维码 PNG](docs/github-repository-qr.png)

## 从 GitHub 安装

| 客户端 | 下载 | 安装方式 |
| --- | --- | --- |
| WorkBuddy | [WorkBuddy 源码](workbuddy/brand-video-workflow) · [备用 ZIP](dist/brand-video-workflow-workbuddy-v1.0.7.zip?raw=true) | 将下方安装提示词发给 WorkBuddy，由它拉取仓库并安装完整技能目录 |
| Codex | [Codex v1.0.7 ZIP](dist/brand-video-workflow-codex-v1.0.7.zip?raw=true) | 解压，把完整的 `brand-video-workflow` 文件夹放入当前客户端识别的 Skill 目录 |

这是公开仓库，任何人可通过链接读取、下载并按说明安装，无需 GitHub 登录。

**WorkBuddy**：复制 [GitHub 安装提示词](INSTALL-PROMPTS.md#workbuddy直接从-github-安装)，让 AI 直接拉取本仓库，将 `workbuddy/brand-video-workflow/` 安装到当前客户端识别的本地技能目录，并检查加载结果。

通常目录为 macOS 的 `~/.workbuddy/skills/` 或 Windows 的 `%USERPROFILE%\.workbuddy\skills\`，应以实际配置为准。当前 Mac 已存在该目录及多个技能；目标客户端的安装与发现仍需实测。

官方“对话搜索市场安装”是另一种入口；本仓库采用 AI 执行本地文件安装。备用 ZIP 也可通过“添加技能 → 上传技能”导入，见[官方说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。

**Codex**：当前官方支持用户级 `.agents/skills` 或项目级 `.agents/skills`。用户级常见位置：

- macOS：`~/.agents/skills/brand-video-workflow/`
- Windows：`%USERPROFILE%\.agents\skills\brand-video-workflow\`

如果现有客户端配置了其他 Skill 位置，使用它实际识别的目录。不要同时在多个搜索目录安装同名副本。Codex CLI / IDE 中通过 `/skills` 查看或用 `$brand-video-workflow` 调用；桌面界面采用当前技能选择器。参见[官方 Skill 指南](https://learn.chatgpt.com/docs/build-skills)。

## 启动

v1.0.7 支持步骤 7 同轮交付建议清单、动作方案和视频 Prompt，用户审阅后才生成；仅要求判断时先交清单。

可直接输入：

> 脚本和静态分镜已确认，请先帮我判断哪些片段需要生成视频、哪些可以直接用静图剪辑，并为建议生成视频的片段给出动作方案和可直接复制到 LibTV 的提示词。先给我审阅，暂不生成视频。

v1.0.6 区分关键帧与视频片段：先确认生成清单，只为已选片段写 Prompt。一组首尾帧对应一段视频；静态落版、参考图和已有视频无需另行生成。

v1.0.5 新增手背薄涂乳霜的完整图生视频 Prompt 示例，步骤 7 首次执行时读取，用于校准动作、接触形变、结束状态与保持项的细节程度。

v1.0.4 将步骤 7 改名为「编写图生视频提示词」：逐镜给出可直接复制到 LibTV 的 Prompt，另列图片、首尾顺序和生成设置。

v1.0.3 修正了自动跑完流程的问题：每一步交付后等待用户回应；“继续”只推进一步，修改意见留在本步。已安装旧版请更新同名目录，并新建会话加载。旧版备份必须放在技能扫描目录之外，隐藏文件夹也可能被加载；实际调用时核对 Base directory，避免同名旧版抢占。

WorkBuddy 导入后，在任务中选择“品牌视频制作｜工作流”，输入：

```text
使用「品牌视频制作｜工作流」，读取我提供的产品资料，从第一步 Marketing Brief 开始。
保留每步规定的字段和信息密度；每次只完成当前一步，展示成果后结束本轮，等我确认或修改。
```

Codex：

```text
使用 $brand-video-workflow，基于这份产品资料从第一步开始，按规定的信息密度每次只做一步，交付后等待我确认。
```

已有项目可指定从当前步骤接续。完整的可转发指令见 [INSTALL-PROMPTS.md](INSTALL-PROMPTS.md)。

## 包内流程

| 阶段 | 步骤 |
| --- | --- |
| Marketing Brief & 创意准备 | 1 确认 Brief；2 整理项目素材 |
| 创意构思 & 脚本撰写 | 3 发散和选择创意；4 撰写脚本 |
| 分镜 & 视觉风格帧开发 | 5 设计分镜；6 生成分镜画面 |
| 内容生成与制作 | 7 编写图生视频提示词；8 生成视频片段；9 匹配字幕、剪辑成片 |
| 审片、修改与交付 | 10 回收反馈与修改 |

包含九项 Brief 决策、每案五个创意维度、四列脚本、七列分镜、镜头生成记录、分轨剪辑与返修要求。原案的完整四个创意、脚本和六镜分镜用于校准展开程度；新项目不固定套用 30 秒、9:16、六镜头或历史模型。

## 兼容性

两个 Skill 包均为 UTF-8 文本和相对路径资源，无需运行安装脚本，没有操作系统专用程序。**每个客户端的同一个 ZIP 可用于 Mac 和 Windows**，无需再拆成四个包。

已检查文件名、大小写、资源引用、编码、元数据、ZIP 解压与源文件一致性。真实客户端导入、资源加载和媒体制作工具仍由目标环境验证，详见 [COMPATIBILITY.md](COMPATIBILITY.md)。

LibTV、可灵、即梦、ChatCut、剪映及 cutccc 是可选制作工具；Skill 不自带这些软件、账号、连接器或付费额度。它会按操作者当前可用工具继续，不能操作时给出可执行输入与交接要求。

## 仓库结构

```text
codex/brand-video-workflow/       Codex 入口、OpenAI 元数据、参考和模板
workbuddy/brand-video-workflow/   WorkBuddy 入口、参考和模板
dist/                            两个可导入 ZIP 和 SHA-256
scripts/validate.py              维护者的包结构校验，不是用户安装依赖
```

两版的 `references/` 和状态模板内容应保持一致；只区分客户端元数据、引用方式及模板目录。校验可运行 `python scripts/validate.py`，维护环境需 PyYAML。不要直接将整个仓库 ZIP 作为单个 Skill 导入；使用 `dist/` 中对应包。
