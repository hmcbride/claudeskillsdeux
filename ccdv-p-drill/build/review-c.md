# Review log: q-c.json (reviewer c)

51 questions: 3.1 (12), 3.2 (12), 3.3 (12), 4.1 (15). Result: 28 confirmed, 5 corrected,
18 judgement, 0 unconfirmed, 0 suggest_task flags. Ids, order, task, type and answers
unchanged. No keyed answer was found to be wrong.

## Corrected

- c-002 (3.1). Nothing factually wrong. The correct option was much the shortest (98
  against 149), as the build flagged. Shortened the two long wrong options and lengthened
  the correct one slightly; lengths are now 97, 108, 104, 101 and the correct option is not
  the longest. Facts re-checked: `diagnostics: null` with low or zero cache reads means the
  requests match but there was no entry to read (expired, or under the minimum cacheable
  length); `system_changed`, `tools_changed` and `previous_message_not_found` are the
  results the wrong options would produce; default lifetime is 5 minutes and a 1-hour
  duration exists. Pages: build-with-claude/cache-diagnostics ("Reading diagnostics
  alongside usage", "Cache miss reason types"), build-with-claude/prompt-caching.
- c-007 (3.1). The explanation said the docs advise header authentication "because source
  addresses can change" as a general rule; the page says this for Claude Platform on AWS.
  Reworded the explanation to say the allowlist does nothing for this recovery and that the
  header advice applies where source addresses can change. Also shortened the second
  correct option, which was the longest (122). Page: manage-claude/opentelemetry/api
  ("Delivery and health").
- c-024 (3.2). Length only: the first correct option was the longest (103); dropped "on
  the same traffic mix", which the stem already states (comparison against the control
  slice). Page: build-with-claude/handling-stop-reasons.
- c-033 (3.3). Length only: the first correct option was the longest (105); tightened the
  wording with no change of meaning. Page: api/opentelemetry/spans.
- c-051 (4.1). Length only: the second correct option was the longest (113); tightened the
  wording. Explanation still matches. Page: engineering/demystifying-evals-for-ai-agents.

## Reference changed, check unchanged

- c-017 (3.2, judgement). Cited the legacy Usage and Cost API page. Changed `ref` to the
  current Usage and Cost Analytics API page, which is the one the OpenTelemetry page points
  to for per-key and per-workspace usage. Downloaded to
  refs/review-c/platform.claude.com_docs_en_manage-claude_usage-cost-analytics-api.md.

## Beta OpenTelemetry names: all verified against the pages

Platform spans (manage-claude/opentelemetry, .../api, .../sdk, api/opentelemetry/spans):
`anthropic.messages.create` (SDK span `CLIENT`, API span `SERVER`), `anthropic.model_request`,
`gen_ai.usage.input_tokens` / `output_tokens`, `gen_ai.response.model`,
`gen_ai.response.time_to_first_chunk`, `gen_ai.conversation.id`, `anthropic.session.id`,
`anthropic.content.truncated`, the `traceparent` sampled flag, `messages.stream()`, content
modes (Metadata only / Full content), ZDR wording, at-least-once delivery and dedup by
trace ID and span ID, `3xx` disabling a destination, dropped spans while disabled, usage by
`api_key_id` from the Usage and Cost Analytics API. Covers c-001, c-005, c-006, c-007,
c-012, c-015, c-016, c-022, c-027, c-028, c-031.

Claude Code and Agent SDK telemetry (code: monitoring-usage, agent-sdk/observability,
agent-sdk/cost-tracking): `OTEL_RESOURCE_ATTRIBUTES` percent-encoding per `query()`,
`OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_RAW_API_BODIES`,
`OTEL_LOG_TOOL_CONTENT`, `prompt` and `prompt_text` on `user_prompt`, the export-interval
variables and flush behaviour, the `console` exporter warning, `TRACEPARENT` injection and
`claude_code.interaction`, `claude_code.api_error` (single event after retries, `attempt`
restarting, later `api_request` on the same `session.id`), `claude_code.subagent_completed`
`total_tokens` (final request only), `claude_code.token.usage` with `query_source`
`subagent` and `agent.name`, `modelUsage` / `model_usage` against `usage`. Covers c-003,
c-004, c-008, c-009, c-011, c-021, c-034.

## Writer's flags

- c-037 (refusal category): confirmed. `reasoning_extraction` is a documented
  `stop_details.category`; a `reasoning` JSON field is a listed trigger; the page says it
  has no recommended fallback model, to change the prompt, and to contact support only if
  a reworded request is still declined. Page: build-with-claude/refusals-and-fallback.
- c-014, c-015, c-020, c-025, c-033: left as judgement. The Claude-specific facts in each
  (stop reasons arrive on HTTP 200, `time_to_first_chunk` exists, 429 and 529 error
  classes, the sampled flag, span kinds) are right and the keyed answer is the best option.
- c-018, c-023, c-051: no suggest_task. c-018 is an alert on cache-read share (3.2 names
  token and cost telemetry alerting; it borders 6.1). c-023 is a per-release dashboard for
  a behavioural regression (3.2; borders 5.3). c-051 isolates the origin of a regression
  among prompt, tool schema and model (4.1). None is a clear misfit.

## Minor observations, no change made

- c-002: the page says diagnostic fingerprints expire "after a short period" without a
  figure, so on a 7 to 10 minute gap a real system could also return
  `previous_message_not_found`. The stem states `null` was returned, so the question holds.
- c-022: the `api_key_id` dimension applies only to Claude Console organisations (Usage and
  Cost Analytics API page). The question does not contradict this.
- c-042: one wrong option (chunking) is noticeably shorter than the rest (70 against about
  100); within tolerance, left as is.
