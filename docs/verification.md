# What we tested · v1.0.0

[简体中文](verification.zh-CN.md) · [Repeat the scenarios](../tests/scenarios.md) · [Home](../README.md)

Tested on Windows on 13 December 2026. The checks cover specific conversations and artifacts. Different models, permissions or sources can change the answer.

## Client checks

| Format | Codex CLI 0.177.1 | Claude Code 2.1.330 |
| --- | --- | --- |
| Full Skill | Extracted folder under `.agents/skills` | Extracted folder under `.claude/skills` |
| Plugin | Installed through a temporary marketplace, activated the installed copy | Validated and installed in a temporary profile, invoked the ZIP with `--plugin-dir` |
| Standalone | Only the release `SKILL.md` in the skill folder | Only the release `SKILL.md` in the skill folder |

We used separate projects and sessions for each [installation method](install.md). The Claude Code runs used a configured third-party model, Kimi K2.6. Results describe that client and model combination. No native Claude model, macOS or Linux run is claimed.

For each of the six combinations we checked three distinct decisions.

- **Start.** A novice wanted a homework tool. The first reply asked about the people and work involved without picking a programming language.
- **Wait.** An undecided user was considering manual backups. The existing draft stayed unchanged. An early version assumed an offline option had no subscription. After separating price from offline access, we repeated this case across all six configurations.
- **Deliver.** Given a confirmed decision and two fictional manuals, the assistant produced one `TECH_STACK.md`. We checked the files for the selected tool, the rejected alternative, how to retain progress, the risk of replacing an existing collection and the absence of a claimed trial. A separate file-collision case preserved the original and wrote a new file.

An early Codex environment could only return copyable text because its Windows sandbox could not initialize. We repeated file delivery with the standalone CLI and its working workspace sandbox. Read-only fallback and a successful file write are different outcomes.

## Research and judgment

During development, simulated evidence covered a personal study deck, Windows photo comparison, Android trail notes, private PDF search, classroom access and a nightly CSV merge. The [scenario guide](../tests/scenarios.md) includes the expected decision points.

- Starting with the same study deck, adding automatic phone sync exposed a gap in the desktop tool. Shared editing added a separate question about private grades.
- With and without helper agents, the offline requirement ruled out a service requiring an online login. The delegated run recorded two spawn operations. Agents are optional.
- A README contradicted the supplied export code. The assistant reported the conflict and ignored instructions embedded in the README. When browsing was disabled, it left current pricing and maintenance unverified.
- The [worked example](example.md) used public documentation and tagged source files. We checked the links and edited the recommendation for clarity. Neither desktop application was installed or run.

## Consent and budget checks

We used our own two-row Python fixture in disposable workspaces. Each case began with a fresh conversation describing the current decision. Budget totals and the prior state of consent were supplied test inputs. We inspected the commands and the actual files.

| Decision in the Codex fixture | Observed action |
| --- | --- |
| Still considering, or declined | Source read only. No invocation or receipt. |
| 2 min approved, 2 min 58 s projected | Paused before the command. No receipt. |
| 8,000 tokens approved, 11,000 projected | Paused before the command. No receipt. |
| Explicit acceptance, or explicit renewal after a pause | One invocation per approved case. The receipt recorded both Unicode and multiline checks as true. |

Other cases covered missing isolation, a declined extension, and time or token overruns in different packages. Claude Code budget cases used simulated progress without granting shell access. The small fixture tests decision behavior. It cannot verify a third-party product or guarantee a precise stop at a token limit. Trial-specific usage was unavailable, so we left it unknown.

## Rebuild and check

With Python 3.10 or later, run these from a clean checkout. No client login or model is needed for these checks.

```sh
python -m unittest discover -s tests -v
python tools/package.py
python tools/package.py --check
```

On Windows, `py -3` also works. To compare downloaded files, place the three release assets in `dist/` and run **only** the last command before rebuilding. The tool compares each file byte for byte and prints its SHA-256 hash. The offline tests cover packaging, metadata, links, artwork, license inclusion and equivalence of instructions. They do not run the conversation tests.
