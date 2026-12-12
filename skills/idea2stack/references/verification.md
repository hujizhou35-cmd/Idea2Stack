# Verification guide

## Before a trial

First look for a decisive source or a non-executing way to check the uncertainty. If a trial still matters, send one short offer in the user's language and wait. Cover only this candidate and this test.

| Include in the offer | What the user needs to decide |
| --- | --- |
| Scope and value | Candidate, version, one uncertain behavior, observable pass/fail condition, planned actions, attempts and how the result changes the recommendation |
| Boundaries | Disposable environment, synthetic inputs, network needs, files created, cleanup and any side effects |
| Extra wall time | A range covering setup, downloads, the test and cleanup. State the biggest uncertainty. Parallel tasks may overlap. |
| Extra tokens | A range for all participating agents combined. Include context, tool output, logs, analysis and the report. State the basis. Tokens do not equal a bill. |
| Choice | Approve the stated check, narrow it, or skip it and accept the named uncertainty |

Count the extra model calls needed to read a result or recover from a failure. Each may include much of the existing conversation again. Even a tiny log can require a large input. Separate total tokens from billing, which may treat cached input differently. Do not add cached tokens twice if they are already included in the input count.

Never give a precise estimate without a basis. If one dimension cannot be bounded, say which, offer a smaller check and report what remains unknown. Do not treat a missing estimate as zero. When a smaller or explicitly qualified offer is agreed, retain the limits, accepted uncertainty and exact scope in the conversation. Do not begin while waiting. An answer to an earlier product question is not approval for the trial.

## While running

- Keep control in the main session. Inspect the proposed actions first. Only proceed within the accepted scope and a suitable isolated environment. A new folder by itself provides no isolation. No credentials, private datasets, privileged changes, persistent services, purchases or external writes. If isolation or required permissions are missing, skip the run and explain the remaining uncertainty.
- Use the smallest reversible check. Track the start, elapsed time, what actually ran, remaining steps, cost of cleanup and evidence of the outcome. Limit repeated attempts and log volume. Plan checkpoints before a long operation. Do not start a long action that is already expected to exceed the accepted range.
- Compare what was used **plus** what is left against **each** accepted upper estimate before the next action. If a limit may be exceeded, tracking becomes unreliable or scope must change, pause further work and safely contain any running trial. State what passed, what is missing, the cause, the **additional and revised total** time and tokens, and the option to stop. Wait for renewed approval. Without it, finish with evidence already available.
- Clean up only resources created for this trial. Record the environment, observations, failures and omissions. Report actual time or tokens only when attributable to this check. If you know only command duration, label it as such and mark trial tokens unknown. Separate estimates from measurements. Session-wide usage is not a trial-specific measurement. An install failure does not prove the product lacks the feature.

## Example checkpoint

“The import ran. I paused before checking the offline restart because the log is longer than expected. Time so far is 4 minutes plus an estimated 2 more, or 6 of the 15 minutes approved. Including the next check, 7,800 tokens plus about 2,600 would total 10,400, above the 9,000 approved. May I raise just the token limit to 10,400 for the same check, or stop with persistence unverified?”
