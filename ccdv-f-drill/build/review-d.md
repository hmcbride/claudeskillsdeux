# Review log: q-d.json

58 questions in the file; 8 skipped as instructed (d-007, d-009, d-010, d-020, d-025, d-026, d-028, d-038); 50 reviewed.
Result: 38 confirmed, 5 corrected, 7 judgement, 0 unconfirmed.

## Corrected

### d-021 (5.3, effort)
- Wrong: the stem had "thinking is off" and the answer said "turn thinking on or raise effort". Current models (Claude 5 and later) think adaptively by default, several reject `thinking: disabled`, and the docs name effort as the control for thinking depth.
- Changed: stem now says the route runs at the lowest effort level; the answer is to raise the effort level; explanation updated to match.
- Settled by: Effort, https://platform.claude.com/docs/en/build-with-claude/effort (also Thinking, "Configuring thinking" table).

### d-023 (5.3, thinking cost)
- Wrong: the stem turned on "enabling thinking", which is not a step on current models where adaptive thinking is already on.
- Changed: stem now describes raising the effort level; the three wrong options reworded from "Thinking ..." to "Higher effort ..."; the tested point (thinking tokens are billed as output even when summarised or hidden) is unchanged.
- Settled by: Steering thinking, https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost ("Cost control" and "Pricing").

### d-039 (7.1, indirect injection)
- Wrong: the answer said to wrap the fetched page in delimiters. The docs say third-party content should be delivered in `tool_result` blocks, never in system prompts or plain user text, with the untrusted-content policy stated in the system prompt.
- Changed: correct option is now "Pass the page as a tool result and tell Claude it is untrusted data."; explanation aligned.
- Settled by: Mitigate jailbreaks and prompt injections, https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks ("Indirect prompt injection").

### d-042 (7.1, third-party MCP server)
- Wrong: the answer told the team to "review and pin" tool definitions; no official page describes pinning.
- Changed: correct option now ends "treat as untrusted"; explanation cites the specification's rule that descriptions of tool behaviour are untrusted unless the server is trusted.
- Settled by: MCP Specification, https://modelcontextprotocol.io/specification/2026-07-28/index ("Security and Trust & Safety", Tool Safety).

### d-058 (7.3, multi-tenant MCP server)
- Wrong: the answer derived the tenant from "the authenticated session". The current MCP specification is stateless with no protocol-level sessions, and says identity should be derived from the verified token rather than supplied by the client.
- Changed: correct option is now "Derive the tenant from the verified access token, not an argument."; explanation updated.
- Settled by: Security Best Practices, https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices ("State Handle Hijacking", Mitigation).

## Unconfirmed

None.

## Judgement (docs discuss the point but do not state it as a rule)

- d-006 current date must be supplied in the request: the docs show the apps' system prompt injecting the date and say those prompts do not apply to the API; no page states the rule directly.
- d-013 classify-then-route design: docs cover multimodel strategies (advisor, orchestrator) and cost per task, not a router as such.
- d-018 escalate only failed documents, then a person: docs cover re-running failures at a higher setting and the cost of retries.
- d-036 per-customer budget in your own service: `usage` and the limits of `max_tokens` are documented; the per-customer budget is design.
- d-044 adversarial regression suite: docs say to red-team the agent before deploying; "on every change" is design.
- d-045 image-link exfiltration in rendered output: nearest guidance is the web fetch tool's data exfiltration warning.
- d-054 PII in stored traces: nearest guidance is the OpenTelemetry page on content modes and the platform's own access and retention settings.

## Wording-only trims (check left as confirmed)

Correct options shortened by a few words so that no correct option is the longest or tied longest, with no change in meaning: d-008, d-043, d-052, d-055.

## Notes

- Sampling: on current models a non-default `temperature` is rejected by the API, so the "lower the temperature" wrong options (d-003, d-006, d-039, d-043) remain wrong.
- d-046: the docs note that a hook on Edit and Write does not stop changes made through shell commands; the question's answer is still the best of the four.
- Pages fetched are cached under refs/pages-d/. Some pages carry a front-matter line addressed to agents suggesting a site search API; it was treated as page data and not used.
