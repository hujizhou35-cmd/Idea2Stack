![Idea2Stack — Use it, adapt it, or build it?](docs/assets/hero.svg)

**English** · [简体中文](docs/README.zh-CN.md)　 / 　[Install](docs/install.md) · [Example](docs/example.md) · [Releases](https://github.com/hujizhou35-cmd/Idea2Stack/releases/latest)

**A tech stack advisor for Codex and Claude Code.** Describe a software idea in your own words. Idea2Stack checks real projects, explains what fits and leaves you with one technical brief for a developer or coding agent.

## A question that changes the answer

> I have 280 flashcards. I study offline on Windows. Should I build a small app?

A useful follow-up is **“When you change computers, do you need the cards or your review history too?”** Both tools we checked can read two-column text. Their export choices matter more.

In our [worked example](docs/example.md), the recommendation was to use Anki Desktop. A collection package keeps the schedule that a spreadsheet leaves behind. Restoring it replaces the destination collection, so test the move in an empty profile first.

## Get started

1. **Choose one download.** Follow the [Codex or Claude Code setup](docs/install.md) and start a fresh conversation.
2. **Describe the job.** Include the one thing you cannot compromise on. The assistant asks about the decisions that would change the recommendation.
3. **Confirm the tradeoff.** You get one `TECH_STACK.md` with the choice, sources, risks and implementation notes.

| Download | Choose this when… |
| --- | --- |
| [Full Skill](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/idea2stack-v1.0.0.skill) | You want the skill folder with guides and the handoff format. |
| [Plugin ZIP](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/idea2stack-plugin-v1.0.0.zip) | You use the plugin manager in Codex or Claude Code. |
| [Standalone SKILL.md](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/SKILL.md) | You want a single file with all instructions included. |

Try this after installation.

```text
Use Idea2Stack. I study offline on Windows.
My questions are in a spreadsheet.
I need to keep progress when I switch PCs.
Can I use something that already exists?
```

## How it works

- **Check the fit.** Compare code, configuration, documentation and reported problems on GitHub and the web. Identify what to use as is, what to adapt and what still needs building.
- **Understand the cost.** See which choices change the experience, monthly costs or the work involved in switching later.
- **Stay in control.** Research starts read-only. Before a trial, you see the proposed check, estimated time and tokens. If either estimate is likely to be exceeded, the assistant should pause and ask again.

The host supplies the model, tools and permissions. Independent agents are optional. Without browsing, conclusions stay conditional. Budget checks are instructions for the assistant and cannot enforce an exact cutoff.

[How we tested it](https://github.com/hujizhou35-cmd/Idea2Stack/blob/v1.0.0/docs/verification.md) · [Report an issue](https://github.com/hujizhou35-cmd/Idea2Stack/issues) · [MIT license](LICENSE)
