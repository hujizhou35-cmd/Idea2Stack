# Research guide

## Search by job and constraint

1. Name the observable outcome and the one condition most likely to disqualify a candidate. Use generic terms in the user's language and relevant ecosystem vocabulary. Search GitHub for complete alternatives and reusable components. Also look for products, primary documentation, release notes, technical discussions and, when relevant, official pricing.
2. Prefer a small set of genuinely comparable projects. Usually inspect two, including a simpler option when one exists. If only one fits, say why. Do not fill a quota. Look beyond the same language or architecture. A user who wants a nightly export may need an existing command and a scheduler.
3. Use repository connectors or hosted file views. Follow the decisive feature from entry point to implementation, required configuration and tests. Look at manifests and lockfiles, packaging and deployment. Distinguish a development dependency from a runtime requirement, a hosted feature from the community edition, and a server that **can** run locally from operation with **no** server. Pin consequential claims to files at a revision or tag when possible.
4. Look for the failure most likely to matter. Check relevant issues and maintainer replies against release notes, fixes and affected versions. Check recent activity, support status, license text, platform support, data export and integration limits. A closed issue alone proves little. Mark an unverified right to modify or redistribute as unresolved. Check current terms separately for hosted services.
5. For each viable path, identify who runs it, what breaks if a service goes away, migration effort, one-time work, ongoing charges and the skills needed for maintenance. Quote units, currency, plan, assumptions, date and source for prices. Never infer an author's motivation from a manifest or claim measured speed from a design.

## Decide how much to reuse

| Finding | Advice to justify |
| --- | --- |
| Hard requirements met through supported settings | Use the product. Name the settings, restrictions and exit path. |
| A small gap has a supported extension point | Adapt it. Identify the boundary, compatibility and upgrade burden. |
| Its implementation is informative but a constraint rules it out | Borrow the idea. Explain the mismatch and what can transfer. |
| Available choices fail a hard constraint | Build only the missing part. Show what existing components still fit. |

When two sources disagree, compare edition, platform, deployment and version before drawing a conclusion. A feature on a roadmap stays unconfirmed. Label each important gap where it affects the decision. Stop when more searching is unlikely to change the choice or when accessible evidence runs out. State limitations instead of asserting that no alternative exists.

## Challenge the first answer

Try removing the most expensive layer. Identify a simpler option that meets today's constraints and the first real requirement it would fail. For AI-assisted development consider current official examples, testability, debugging and how someone else can take over. Do not assume a popular framework solves those problems. Where switching later would be painful, explain a reversible choice now.
