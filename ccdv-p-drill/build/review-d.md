# Review log: q-d.json (reviewer d)

51 questions checked (4.2: 15, 5.1: 12, 5.2: 12, 5.3: 12). Result: 24 confirmed,
5 corrected, 22 judgement, 0 unconfirmed. No `suggest_task` flags.

Pages read: refs/pages-d/ (postmortem.txt, evals.txt, model-ids.md, deprecations.md,
errors.md, refusals.md, stop-reasons.md, mig-opus55.md, plugin-evals.md, eval-builder.md,
hallucinations.md, develop-tests.md) and two new downloads in refs/review-d/
(sdk-permissions.md, sdk-user-input.md).

How `check` was set: "corrected" marks a change to what a question says or claims. Three
questions had option wording trimmed for length only (d-005, d-012, d-029) and one had
only its reference changed (d-011); those keep their original `check` and are listed
under "Other edits".

## Corrected

- d-028 (5.2). The stem's figures did not add up: 450 human passes, 458 judge passes and
  12 of 50 failures caught gives 432 of 500 agreeing (86%), not the stated 91%. Changed
  the judge's pass count to 481 (443 agreed passes + 12 caught failures = 455 = 91%).
  The answer and the explanation's 24% failure recall are unchanged. Settled by
  arithmetic; the calibration point is in "Demystifying evals for AI agents".
- d-008 (4.2). Two answers were defensible: "roll back both changes" is the
  mitigate-first move that d-001 keys as correct. Added to the stem that restoring the
  old index takes several hours, and adjusted the explanation to match, so comparing the
  four version cohorts from existing traces is clearly the better first step. Judgement
  question; closest page is the postmortem article (difficulty connecting reports to
  changes).
- d-038 (5.2, flagged for temperature). The stem and answer hold: the Opus 5.5 migration
  guide says to omit `temperature`, `top_p` and `top_k`, and that sampling parameters
  return a 400 error. The explanation said newer models reject "non-default" sampling
  parameters, which that page does not say. Reworded to the page: omit `temperature`,
  and a value of 0 never guaranteed identical outputs. The two-of-three vote detail is
  confirmed in the plugin evals page (grader types table). Option and explanation were
  already in line after the writer's shortening.
- d-035 (5.2, flagged for refusal category). `stop_details.category` of
  `reasoning_extraction`, its `<thinking>`-section trigger, the advice to use adaptive
  thinking and ask for a short explanation, and "no recommended fallback model, so change
  the prompt rather than retry" are all in "Refusals and fallback" (Keep reasoning in
  thinking blocks). The explanation inferred "same-model retries are unlikely to help"
  from the missing fallback; replaced with the page's own statement.
- d-043 (5.3). The explanation named "outcome metrics", which the shortened correct
  option no longer states. Explanation now says a random, representative sample scored
  by a judge, matching the option. Source: "Demystifying evals" (user feedback is sparse,
  self-selected and skews toward severe issues).

## Other edits (check unchanged)

- d-005, d-012, d-029: option lengths evened out. In each, the longest wrong option was
  shortened a little and the correct option trimmed so it is not the longest; no meaning
  changed. d-029's explanation now says "concrete pass and fail criteria" to match its
  option. The build's length rule no longer fires on any question in the file.
- d-011 (flagged as a loose citation): reference changed from "Building effective agents"
  to the Agent SDK page "Configure permissions"
  (https://code.claude.com/docs/en/agent-sdk/permissions), which describes deny rules
  that block a tool in every mode and routing calls to an approval callback. That is the
  deterministic control the answer relies on. Still a judgement question: the stem is
  not SDK-specific.

## Flagged by the writer, checked and left as they are

- d-026, d-036, d-037 (plugin eval specifics). Every detail is in the plugin evals page:
  quick every-change suites should use only graders that do not call a judge, with
  `--ablation none` where the delta is not needed; an `llm` judge over `trace` sees the
  first 12 and last 12 messages while `regex` sees all; "suspect the judge before the
  plugin" when `tool_used: Skill` passes and the delta is negative; `--judge-model` and
  `--threshold` behave as stated. Accurate and filed under the right skills (CI gates,
  judge reliability). They are narrower than the exam guide's wording, which names no
  product-specific eval tool, so they are the first candidates to drop if the bank
  should stay closer to the blueprint. That is a scope decision, not an accuracy one.

## Skill fit

No clear misfits. d-051 (continuous production probes) borders on 3.2 and d-035 on 2.1,
but each fits its filed skill.
