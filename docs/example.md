# Keep the review history, skip the custom app

[简体中文](example.zh-CN.md) · [Home](../README.md)

**Decision for this scenario** · Use Anki Desktop on Windows. Import the questions once. Move the whole collection when changing computers. The user accepts a manual transfer, so there is no sync service to build or operate.

This is an edited example from an Idea2Stack evaluation with a fictional brief and real public sources. We checked the documentation and source files on 13 December 2026. We did not install or run the two products.

## What changed the decision

A learner has 280 personal question and answer pairs in a two-column UTF-8 file. They can go online for installation but need to study offline, without an account or a subscription. They want the next review to depend on recall and need the schedule to survive a change of PC.

“No server” meant **nothing for the learner to operate**. A process used internally on the same computer is fine. This matters because Anki [starts a local media service](https://github.com/ankitects/anki/blob/26.11/qt/aqt/main.py#L1884-L1894) and [binds to the local computer by default](https://github.com/ankitects/anki/blob/26.11/qt/aqt/mediasrv.py#L203-L218). A policy banning all local listeners would require a different assessment.

## Two viable imports, different moves

| Check | Anki Desktop | Mnemosyne 2.11 |
| --- | --- | --- |
| Can it read the existing cards? | [The importer](https://docs.ankiweb.net/manual/importing/text-files) accepts UTF-8 and tab separators. Preview both columns first. | [The TSV reader](https://github.com/mnemosyne-proj/mnemosyne/blob/2.11/mnemosyne/libmnemosyne/file_formats/tsv.py#L34-L95) handles two fields as front and back. |
| What keeps the review schedule? | A [collection package](https://docs.ankiweb.net/manual/exporting) includes the schedule for all decks. | [The card exporter](https://github.com/mnemosyne-proj/mnemosyne/blob/2.11/mnemosyne/libmnemosyne/file_formats/mnemosyne2_cards.py#L134-L155) resets review fields outside database merge mode. Do not rely on an ordinary card export alone. |
| What needs attention? | Importing a collection replaces the target's current cards. | A separate database backup and restore procedure would need verification. [Anonymous log upload](https://github.com/mnemosyne-proj/mnemosyne/blob/2.11/mnemosyne/pyqt_ui/getting_started_dlg.ui#L147-L156) is preselected in this version's setup UI. |

Mnemosyne may be a good fit with a verified database transfer. Anki has a documented transfer format for precisely the information the learner cares about. This comparison concerns the selected versions and export routes only.

## What the developer needs to know

- **Use the existing desktop app.** The [free computer edition](https://apps.ankiweb.net/) schedules reviews based on responses. The [AnkiWeb account](https://docs.ankiweb.net/manual/syncing) is for sync. [Desktop study does not require that account](https://forums.ankiweb.net/t/what-is-userid/14780). No custom user interface, account system or backend is justified here.
- **Preserve the source.** Keep a copy of the TSV. Preview a few rows with non-English characters, verify the separator and front/back mapping, and inspect repeated first fields before importing the rest. A row count alone can hide duplicate handling.
- **Move the schedule safely.** Keep a second copy of the [collection backup](https://docs.ankiweb.net/manual/backups). Export `.colpkg` with media if needed. Restore into a new, empty profile first. Compare the card count, recent review history and next review on several cards before retiring the original. Never test a restore against the only copy.
- **Revisit if circumstances change.** Automatic phone sync would reopen the account and data location decisions. Shared editing with private progress would add access control and conflict handling. Verify those separately before promising either.

**Still unverified** · Offline review, the actual import and a complete restore on the learner's machines. These are suggested checks, not test results.
