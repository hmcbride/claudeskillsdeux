# Review log: q-c.json

56 questions. 34 confirmed, 17 judgement, 5 corrected, 0 unconfirmed.

Pages read are cached in refs/pages-c/.

## Corrected

### c-018 (stop reason `refusal`)
- Wrong: the correct option said to treat the refusal as final and tell the user it was declined. The docs say a refused request can usually be answered by retrying it on another Claude model, and the quick reference for `refusal` says to read `stop_details` and retry on a fallback model.
- Changed: the correct option is now "Stop resending it; read `stop_details` and retry on a fallback model instead." The explanation was rewritten to match. Stem, wrong options and answer position are unchanged.
- Page: https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons (ref), https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback (ref2)

### c-015 (stop reason `pause_turn`)
- Wrong: the explanation described `pause_turn` as a long-running turn being paused. The docs define it as the server-side sampling loop reaching its iteration limit while running server tools.
- Changed: explanation only. The answer (send the response content back so Claude continues) was already right.
- Page: https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons

### c-028 (subagent statements, multi)
- Wrong: the wrong option "A subagent automatically receives the parent's whole conversation history" is true of a forked subagent, which the docs describe as a subagent that copies the conversation so far.
- Changed: the option now starts "Every subagent automatically receives...", which is false, and the explanation refers to a standard subagent starting fresh.
- Page: https://code.claude.com/docs/en/agent-sdk/subagents

### c-021 (subagent rediscovers the problem)
- Wrong: the explanation said flatly that a subagent does not inherit the parent's conversation; forks are the documented exception.
- Changed: explanation only, now "Unless it is started as a fork, ...". Answer unchanged.
- Page: https://code.claude.com/docs/en/agent-sdk/subagents

### c-056 (regression after a release)
- Wrong: the explanation gave "a model alias resolving differently" as an example cause. The docs say current model ids, including dateless ones, are pinned snapshots and not evergreen pointers.
- Changed: explanation only, the example is now "a different model id in the configuration". Answer unchanged.
- Page: https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions

## Unconfirmed

None.

## Notes on judgement items

- c-001 to c-010 (workflow versus agent): the three index files contain no page that sets out the workflow patterns (chaining, routing, parallelisation, orchestrator-workers, evaluator loop) as rules. Each is marked judgement and referenced to the closest guidance read: "Chain complex prompts" and "Subagent orchestration" in Prompting best practices, the intent-classifier routing advice in the Customer support agent guide, the agentic and server-side loop descriptions in How tool use works, least privilege in Mitigate jailbreaks and prompt injections, and the benefits list in Subagents in the SDK. Nothing in those pages contradicts the answers.
- c-035, c-037, c-041, c-044, c-053, c-054, c-055: design or debugging judgement; the referenced page covers the underlying fact (who runs the agent, memory guidance, eval design, statelessness, where tools run, request ids) but not the exact recommendation.
- c-047: the 529 meaning and retrying are documented; falling back to another model on overload is a design choice the errors page does not state.
