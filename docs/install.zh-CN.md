# 安装 Idea2Stack

[English](install.md) · [中文主页](README.zh-CN.md) · [下载](https://github.com/hujizhou35-cmd/Idea2Stack/releases/latest)

同一个客户端选**一种**安装方式即可。重复安装可能让两个同名技能同时出现。Idea2Stack 只包含指令和参考资料，不需要额外的后台服务、运行库或专用 API 密钥。请先登录你常用的 AI 客户端。

## 1 · 完整 Skill 包

下载 [Skill 压缩包](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/idea2stack-v1.0.0.skill)。它是 ZIP 格式。如果解压软件无法识别 `.skill`，可以复制一份并将后缀改为 `.zip`。解压后，把整个 `idea2stack` 文件夹放到下面任一对应位置。

| 客户端 | 只在一个项目中使用 | 本人所有项目可用 | 新对话中的调用方式 |
| --- | --- | --- | --- |
| Codex | `.agents/skills/idea2stack/` | `~/.agents/skills/idea2stack/` | `$idea2stack` |
| Claude Code | `.claude/skills/idea2stack/` | `~/.claude/skills/idea2stack/` | `/idea2stack` |

Windows 上的 `~` 表示你的用户文件夹。若只装在单个项目里，请打开该项目并新建对话。找不到技能时，检查文件路径是否以 `idea2stack/SKILL.md` 结尾，中间不能多套一层同名文件夹。

## 2 · Plugin 插件包

同一份插件支持两种客户端。可以从 GitHub 仓库安装，也可以使用[下载的插件 ZIP](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/idea2stack-plugin-v1.0.0.zip)。

### Codex

在装有 Codex 命令行工具的终端里逐行执行。

```sh
codex plugin marketplace add hujizhou35-cmd/Idea2Stack
codex plugin add idea2stack@idea2stack
```

使用本地 ZIP 时，先解压到单独的文件夹，保留隐藏目录，再把第一行的 `hujizhou35-cmd/Idea2Stack` 换成该文件夹的路径。新建对话，告诉助手“使用 Idea2Stack”。如果客户端显示带前缀的名字，按技能列表里的名称调用。

### Claude Code

在终端里逐行执行。

```sh
claude plugin marketplace add hujizhou35-cmd/Idea2Stack
claude plugin install idea2stack@idea2stack
```

重新启动会话，用 `/idea2stack:idea2stack` 调用。只想试一次时，可以在下载目录里运行 `claude --plugin-dir ./idea2stack-plugin-v1.0.0.zip`。这种方式只在本次会话生效。

## 3 · 单文件

下载发布页的 [SKILL.md](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/SKILL.md)，三份指南已经合并在里面。仓库 `skills/idea2stack/` 下的源文件则依赖旁边的参考资料。

把发布页的单文件交给能阅读 Markdown 的助手，请它按文件里的说明工作。也可以按第一种方法建好 `idea2stack/` 目录，只放这个文件。单文件本身不能给助手增加联网、隔离运行或写入文件的权限。

## 第一次使用

在调用指令后写上自己的需求。例如，“我有一张题目表，想离线刷题。有什么现成工具可以用？”助手会追问影响选择的关键细节，已知条件充分时直接调查。等你确认取舍后，再写技术说明。

无法联网时，可以提供相关文档片段和本地资料，留意结论中哪些还没核实。如果助手建议试跑，先看预计增加的时间、token 和隔离方式。你可以拒绝。客户端无法写文件时，助手会返回可以直接保存的 Markdown 正文。

[Codex 技能](https://learn.chatgpt.com/docs/build-skills) · [Codex 插件](https://developers.openai.com/plugins/build/plugins) · [Claude Code 技能](https://code.claude.com/docs/en/skills) · [Claude Code 插件](https://code.claude.com/docs/en/plugins/install)
