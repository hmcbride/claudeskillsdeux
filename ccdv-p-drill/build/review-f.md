# Review log: q-f.json (reviewer f)

45 questions reviewed (f-001 to f-015 skill 2.4; f-016 to f-045 Domain 8).
Result: 34 confirmed, 2 corrected, 9 judgement, 0 unconfirmed. No suggest_task flags.

Pages read: the writer's cache in refs/pages-f/ (text read for each cited page), the
contextual-retrieval text in refs/pages-c/, the API errors, deprecations, API versioning and
Fable migration pages in refs/pages-b/ and refs/pages-d/, and one new download,
refs/review-f/cli-reference.md (https://code.claude.com/docs/en/cli-reference.md).

## Corrected

### f-036 (8.3, resume after SIGTERM)
- Wrong: the keyed option said to "record the session ID from JSON output". The headless
  page ("Stop a run with SIGTERM") says a run stopped with SIGTERM exits 143, leaves the
  turn unfinished and "records no result for it", so the final JSON result that carries
  `session_id` is never printed. The option could not work as written.
- The resume claim itself is supported: the same section says that when you resume the
  session Claude Code leaves the interrupted turn as it is and the next prompt drives the
  conversation (`CLAUDE_CODE_RESUME_INTERRUPTED_TURN=1` continues the turn instead).
- Changed: option now reads "Give the first run a fixed `--session-id` and start each later
  run with `--resume` on that ID." Explanation rewritten to match. Added `ref2` to the CLI
  reference, which documents `--session-id` and `--resume`.
- Settled by: https://code.claude.com/docs/en/headless (SIGTERM section, continue
  conversations) and https://code.claude.com/docs/en/cli-reference.
- The other options check out: `/rewind` checkpoints are per session (checkpointing page);
  `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` set to `0` removes the background-wait cap
  (headless page) and has nothing to do with a supervisor's signal.

### f-029 (8.2, seats and check source)
- Wrong: style only. A keyed option was the longest of the five, against WRITE.md rule 2.
- Changed: keyed option shortened to "Fill the seat from `humans`, excluding `!pr/authors`
  and `!acme-agent`, on every path."; the Code Review frequency distractor lengthened by
  "on this repository". No change of meaning, answer or explanation.
- Facts confirmed on https://code.claude.com/docs/en/approvals-github-rules (`seats: 1`
  can be filled by the author; a machine user counts as a person; `[humans, "!pr/authors",
  "!acme-ci"]` form) and https://code.claude.com/docs/en/approvals-setup (set the required
  check's source to the Claude app; "any source" accepts a same-named check from elsewhere).

## Writer's flags, all checked

- f-006, forced `tool_choice`: confirmed. API errors page (refs/pages-b/errors.md,
  "Forced tool use not supported"): current models return a 400 for `tool_choice` of type
  `any` or `tool`; `auto` and `none` are accepted. The citations page confirms the 400 for
  citations with `output_config.format` and the one-line-per-field pattern; the search
  results page confirms mixed citation settings are an error.
- f-013, `temperature`: confirmed. Model deprecations page (refs/pages-b/deprecations.md):
  `temperature`, `top_p`, `top_k` return a 400 when non-default on newer models, and are
  removed for every model in API version 2026-10-21 (api-versioning page). The question's
  wording ("newer models reject non-default `temperature`") is still true.
- f-021, flags from another page: `--max-turns` and `--max-budget-usd` confirmed on the CLI
  reference (both print mode only). Added `ref2` to the CLI reference; `ref` stays on the
  Monitoring page, which confirms the three metric names. Check stays "judgement".
- Code Review (f-024, f-027, f-028, f-030): levels Quick, Standard, Deep; triggers "Once
  after PR creation", "After every push", "Manual (@claude review)"; every push multiplies
  cost; reviews are skipped when the spend limit is reached; `REVIEW.md` caps nits, skips
  what CI enforces, can redefine Important, and is read from the base or default branch,
  never from the pull request's own changes; exclusions and caps need a protected default
  branch. All as the questions state.
- Approvals in observe mode (f-024, f-025, f-026, f-029): `mode: observe`, check title
  prefix "(observe mode)", check normally counts as passing, Claude does not approve,
  `@claude approvals rerun` on open pull requests and keep them out of the merge queue
  until then, GitHub required approvals no higher than one. All as stated.
- Headless fields (f-034, f-035): `permission_denials` in the final result message with
  `stream-json`; `dontAsk` denies calls that would prompt; a `url` entry with no `type` is
  skipped by validation, the run exits cleanly, and with stderr captured the skip is
  reported only in `mcp_server_errors` on `system/init`, a key omitted when empty. All as
  stated.

## Notes on confirmed questions (no change made)

- f-031: the stem's "then stopped entirely" within two weeks fits the older 7-day expiry
  better than the current 30-day one; the explanation gives no figure, so nothing is wrong.
- f-039: the fix works only when `managedSourcesBehavior` is set in the highest-ranked
  source (here the server-managed one). The option does not say where; the explanation's
  alternative (consolidate in one source) is also on the page. Left as is.
- f-041: the stem has developers overriding a managed `ANTHROPIC_BASE_URL`; the page does
  not say whether that is possible without `allowedProviders`, but the keyed control and
  its effect are quoted from the LLM gateway page, so the answer stands.

## Misfiled

None. f-006 (citations with structured outputs) sits in a batch scenario but tests
grounding by citation, which is 2.4.
