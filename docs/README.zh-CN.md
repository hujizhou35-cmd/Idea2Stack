![Idea2Stack · 直接用、改一改，还是自己做？](assets/hero.svg)

[English](../README.md) · **简体中文**　 / 　[安装指南](install.zh-CN.md) · [选型案例](example.zh-CN.md) · [下载](https://github.com/hujizhou35-cmd/Idea2Stack/releases/latest)

**给 Codex 和 Claude Code 用的技术选型顾问。** 你用平常的话描述想法，Idea2Stack 去查现成软件和开源项目，解释它们离你的需求还差什么，再把确认后的选择写成一份开发者和编程 AI 都能接手的技术说明。

## 一句话，可能改变整个方案

> 我有 280 张复习卡，平时用 Windows 电脑离线背题。值得自己做个软件吗？

有个问题比选哪种编程语言更重要。**换电脑的时候，你只想带走题目，还是连上次背到哪里、下次哪天复习都要保留？**

我们查到的两款软件都能导入两列文本。区别在迁移进度的方式。[这次选型](example.zh-CN.md)推荐直接使用 Anki 桌面版。导出整个集合可以保留复习安排，但恢复时会覆盖目标集合，应该先在空白用户配置中试一次。

## 三步开始

1. **选一种安装方式。** 按 [Codex 或 Claude Code 安装指南](install.zh-CN.md)完成设置，再开一个新对话。
2. **描述想法。** 先说最不能妥协的条件。遇到会改变结论的问题，助手会追问。
3. **确认关键取舍。** 最后拿到一份 `TECH_STACK.md`，里面有技术选择、证据来源、风险和实施注意事项。

| 下载 | 适用场景 |
| --- | --- |
| [完整 Skill 包](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/idea2stack-v1.0.0.skill) | 希望直接使用完整技能文件夹，包含调研指南与交付格式。 |
| [Plugin 插件包](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/idea2stack-plugin-v1.0.0.zip) | 习惯通过 Codex 或 Claude Code 的插件功能安装。 |
| [独立 SKILL.md](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/SKILL.md) | 想把全部指令放在一个文件里交给 AI 阅读。 |

安装后可以直接这样说。

```text
用 Idea2Stack 帮我看一下。
我想在 Windows 电脑上离线刷题。
题目已经整理成表，换电脑要保留复习进度。
有没有现成工具能直接用？
```

## 它会帮你查什么

- **现成工具差在哪儿。** 从 GitHub 和公开网页核对源码、配置、官方说明和用户反馈，找出能直接使用、值得改造和需要自己开发的部分。
- **选择有什么后果。** 说清楚哪些决定会影响使用体验、日常支出，以及以后想换方案时有多麻烦。
- **值不值得实际试用。** 默认只读调查。需要试跑时，先说明验证目标、额外时间和 token 消耗，得到同意再运行。预计任一项超出约定时，先停下来重新询问。

模型、工具和权限由你使用的 AI 平台提供。没有子助手时可以逐项调查。无法联网时会标出未经核实的内容。预算检查靠助手分步判断，无法保证精确到某一个 token 自动停止。

[测试记录](https://github.com/hujizhou35-cmd/Idea2Stack/blob/v1.0.0/docs/verification.md) · [反馈问题](https://github.com/hujizhou35-cmd/Idea2Stack/issues) · [MIT 许可证](../LICENSE)
