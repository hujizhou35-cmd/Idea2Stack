# Handoff guide

Write in the user's language. Put a short recommendation first, followed by the detail a developer would need without this conversation. Keep the document proportionate. Adapt the headings below to the project and omit inapplicable sections.

1. **Decision and scope.** State the chosen route, intended user, core workflow, date of the investigation, confirmed constraints and explicit exclusions. Separate what the user accepted from advice and unresolved assumptions.
2. **Existing options.** Record the relevant product, edition, release or commit, direct evidence, fit, disqualifying gap and what to reuse. Explain what would have to change. Distinguish a feature mentioned by its author, behavior traced in code and a result tested here.
3. **Recommended stack.** Name each necessary part, its job, the choice and why it fits. State compatible versions where consequential and verified. For adoption, list the actual product, dependencies, deployment and settings. For adaptation, identify extension points and local changes. Mark an unnecessary service as omitted if that decision matters.
4. **Tradeoffs.** Give a credible alternative, why it lost, costs and assumptions, and the concrete condition that would change the choice. Distinguish ongoing service costs from one-time trial estimates.
5. **Implementation cautions.** Tie each material risk to its effect, a mitigation and a way to check it. Address relevant failure modes such as backup restoration, offline conflicts, third-party limits, upgrades, sensitive data, licensing and migration. Include trial results or why a check was skipped and the decision that remains conditional.
6. **Evidence.** Place links beside important claims or use a short numbered source list with references in context. Prefer exact files, official pages and dated issue or release records. For supplied local material use a non-sensitive identifier. Keep guesses out of the confirmed section.

A good note is concrete. “Store a stable question ID before adding sync. If a deck is renamed, prior attempts should still resolve to the same question.” A reminder like “consider scalability” does not tell a developer what to protect.

Before delivery, check that each hard constraint is reflected in a choice or a visible unresolved item. Check that the file stands on its own, contains no personal paths or secrets and makes no claims beyond the evidence. Do not produce a separate transcript, plan, ticket list or implementation.
