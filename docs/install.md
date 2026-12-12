# Install Idea2Stack

[简体中文](install.zh-CN.md) · [Home](../README.md) · [Downloads](https://github.com/hujizhou35-cmd/Idea2Stack/releases/latest)

Choose **one** of the three downloads per client. Installing both a skill folder and a plugin can expose duplicates. The skill adds instructions and guides. It has no background service, hooks, package dependencies or API key of its own. Use a client you have already signed in to.

## 1 · Full Skill

Download the [Skill archive](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/idea2stack-v1.0.0.skill). It is a ZIP file. If your archive tool does not recognize `.skill`, rename a copy to `.zip`. Extract it and place the **one folder** named `idea2stack` in the location for your client. Keep its contents together.

| Client | In one project | In your home folder | Start a new chat with |
| --- | --- | --- | --- |
| Codex | `.agents/skills/idea2stack/` | `~/.agents/skills/idea2stack/` | `$idea2stack` |
| Claude Code | `.claude/skills/idea2stack/` | `~/.claude/skills/idea2stack/` | `/idea2stack` |

On Windows, `~` means your user folder. For a project install, open that project in your client. If the skill is missing, check that the path ends in `idea2stack/SKILL.md` with no extra folder in between.

## 2 · Plugin

The plugin packages the same skill for both clients. Use the GitHub repository as a marketplace or use a [downloaded Plugin ZIP](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/idea2stack-plugin-v1.0.0.zip).

### Codex

In a terminal with the Codex CLI installed, run the following commands one at a time.

```sh
codex plugin marketplace add hujizhou35-cmd/Idea2Stack
codex plugin add idea2stack@idea2stack
```

For a local copy, extract the ZIP into its own folder and pass the path to that folder instead of `hujizhou35-cmd/Idea2Stack`. Keep the hidden directories. Start a fresh session and ask to use Idea2Stack. Check the skill picker if your client displays a qualified name.

### Claude Code

In a terminal, run the following commands.

```sh
claude plugin marketplace add hujizhou35-cmd/Idea2Stack
claude plugin install idea2stack@idea2stack
```

Start a new session and invoke `/idea2stack:idea2stack`. For a **single session** with the downloaded plugin, open the download directory and run `claude --plugin-dir ./idea2stack-plugin-v1.0.0.zip`. This does not install the plugin permanently.

## 3 · Single file

Download [SKILL.md](https://github.com/hujizhou35-cmd/Idea2Stack/releases/download/v1.0.0/SKILL.md) from Releases. It includes all three guides. The source file inside `skills/idea2stack/` refers to adjacent guides and needs that folder.

Give the release file to an assistant that can read Markdown and ask it to follow the file. Or put just this file in the `idea2stack/` folder from option 1. A file alone cannot give the assistant internet access, a safe place to run trials or the ability to write files.

## Try it

After the invocation, describe a real constraint. For example, “I have a spreadsheet of questions and want to study offline. What existing tools should I check?” The assistant should ask about an important missing detail or begin research if the brief is clear. It should wait for you to accept the tradeoff before writing the document.

If browsing is unavailable, provide public links plus relevant excerpts or local material. Check the evidence labels. For a proposed trial, review the extra time, token estimate and isolation. You can say no. A restricted client can return the brief as copyable Markdown.

[Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Codex plugins](https://developers.openai.com/plugins/build/plugins) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Claude Code plugins](https://code.claude.com/docs/en/plugins/install)
