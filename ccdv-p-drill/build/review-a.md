# Review log: q-a.json (51 questions, Domain 1)

Reviewer a. Every question was checked against the page text in refs/pages-a (the
writer's cache, read afresh). No extra pages were needed, so refs/review-a/ is empty.

Result: 42 confirmed, 4 corrected, 5 judgement, 0 unconfirmed. No suggest_task flags.

## Corrected

### a-008 (1.1) explanation
- Wrong: the explanation said the billing boundary "only holds if the coordinator does not
  declare the server and inline agents are turned off". The page says an inline agent uses
  the MCP servers of the agent the session runs, so removing the server from the
  coordinator is what removes inline agents' access. Disabling `inline_agents` restricts
  delegation to listed agents; it is not a condition for the boundary.
- Changed: explanation only. Keyed answer unchanged.
- Page: managed-agents/multiagent-orchestration ("MCP servers are agent-scoped ... You
  can't limit an inline agent this way").

### a-016 (1.2) explanation
- Wrong: the explanation said file isolation can come "from separate working copies or
  from file checkpointing". Checkpointing reverts a session's tracked edits; it does not
  isolate two sessions running at once in one checkout.
- Changed: last sentence of the explanation. Keyed answer unchanged.
- Page: agent-sdk/sessions ("Forking branches the conversation history, not the
  filesystem") and agent-sdk/file-checkpointing.

### a-036 (1.3) stem and explanation
- Wrong: the stem required the loop "inside its own service process" with "in-process"
  tools, and the explanation said the SDK runs "in its own process". The overview
  describes the Agent SDK as a library that runs the Claude Code binary, embedded in an
  application "in a process you operate". The loop is not literally inside the service
  process.
- Changed: stem now says the agent must run in a process the team operates, with custom
  tools and hooks in its own application code; explanation brought in line. Check moved
  from judgement to corrected, since the overview's comparison table supports the answer.
- Page: agent-sdk/overview (comparison of Agent SDK, Client SDK tool runner and Managed
  Agents).

### a-048 (1.4) reference
- Wrong: the cited page (manage-tool-context) covers tool search, programmatic tool
  calling, caching and context editing, but not compaction, which is the keyed answer.
- Changed: `ref` now points to the compaction overview ("Compaction replaces the older
  turns of a conversation with a summary"); the old page is kept as `ref2` because it
  supports the points about caching and tool search. The correct option was also trimmed
  (see below).
- Page: build-with-claude/compaction.

## Length-only trims (check value left as it was)

WRITE.md says the correct option must not be the longest. In these questions it was, by a
few characters. I shortened the correct option without changing its meaning and left
`check` as confirmed or judgement, since nothing about accuracy changed:
a-001, a-009, a-011, a-012, a-016, a-021, a-028, a-035, a-037, a-039, a-044, a-045, a-048.

If these should count as "corrected" under a strict reading of REVIEW.md, that would add
11 (a-016 and a-048 are already counted).

## Flagged questions: outcome

- a-031 (zero data retention and Managed Agents): confirmed. The overview says Managed
  Agents is "not currently eligible" for Zero Data Retention, with self-hosted Managed
  Agents as the one exception; the question's "standard cloud form" wording respects that.
- a-039, a-040 (mid-conversation system messages and tool changes): confirmed. The page
  states that editing top-level `system` invalidates the cache, that a `role: "system"`
  message keeps the prefix, that `tools` sits earlier in the prefix than `system`, and
  that a tool declared with `defer_loading: true` is withheld until a `tool_addition`
  block surfaces it. Note: system messages are stable on the listed models; tool changes
  are beta. The questions do not claim otherwise.
- a-049 (on-demand compaction): confirmed. The compaction overview's table gives the
  three "choose it when" conditions the stem uses, and says threshold compaction runs
  inside the request that reaches the threshold.
- a-013: judgement, sound. Per-tool policy overrides (`configs`) are on the cited page.
- a-036: corrected, see above.

## Skill fit

No clear misfits. a-050 (memory tool handler: tenant scoping and path traversal) borders
on 7.2, but persistent memory is named in 1.4, so it stays.
