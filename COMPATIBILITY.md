# 品牌视频工作流兼容性

## 支持环境

Mac 与 Windows 使用同一客户端对应的包。包内只有 Markdown、YAML 和文本模板，安装无需脚本、二进制文件、Python 或 FFmpeg。实际生成和剪辑使用测试者可访问的媒体工具。

## 安装

- **WorkBuddy** 下载 `brand-video-workflow-workbuddy-v1.0.1.zip`，进入「专家·技能·连接器 → 技能 → 添加技能 → 上传技能」，选择本地 ZIP，然后在新任务中选用该技能。[WorkBuddy 安装指南](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)
- **Codex** 解压 `brand-video-workflow-codex-v1.0.1.zip`，将完整的 `brand-video-workflow/` 放入项目根目录的 `.agents/skills/`，用 `$brand-video-workflow` 调用。[Codex Skill 指南](https://learn.chatgpt.com/docs/build-skills)

## 已检查与待实测

两版的 YAML、UTF-8、相对引用和大小写已通过文件检查。目录与 ZIP 均无 Windows 非法字符、保留名和大小写冲突。两个 ZIP 可完整读取，内容与各自源目录一致，两版的阶段参考资料和模板相同。当前 v1.0.1 下载包已与源文件逐字节比对并完成解压回读。[WorkBuddy 技能格式](https://open.workbuddy.cn/docs/skill)

客户端待实测。确认 WorkBuddy 能导入和调用技能、读取阶段参考与模板，并确认 Codex 能发现和调用技能。Windows 上需实际运行一次 WorkBuddy 全流程，检查媒体工具和生成素材，再打开剪辑工程确认轨道可编辑。


检查日期：2026-12-09。此处“通过”指文件与包结构检查；不等于所有客户端版本或媒体服务都已完成端到端测试。
