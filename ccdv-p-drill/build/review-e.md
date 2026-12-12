# Review log: q-e.json (reviewer e)

57 questions: 6.1 (12), 6.2 (12), 7.1 (11), 7.2 (11), 7.3 (11).
Result: 46 confirmed, 4 corrected, 7 judgement, 0 unconfirmed. 1 suggest_task flag.

Pages read: the writer's cache in refs/pages-e/ (read afresh, not trusted), plus
refs/review-e/mcp_security_best_practices_2026-07-28.md (downloaded) and
refs/review-e/nist_600-1_extracted.txt (text I extracted from the cached NIST AI 600-1 PDF
with a small script that decodes the PDF's own font maps; a few capital letters come out
wrong, for example "dhe" for "The", but the text is readable).

## Corrected

### e-002 (6.1, cache duration) - writer's flag
- What was wrong: the explanation presented the 1-hour duration as the plain rule. The page
  now adds model-specific rows: on several current models, keeping the 5-minute cache warm
  with keep-alive requests can cost less than the 1-hour duration.
- Why the key stands: keep-alive is not among the four options. Against "leave the default
  alone", "switch to 1 hour after the pause" and "compact every turn", the 1-hour duration
  chosen at the start is still the best. The stem's pattern (about 1 turn in 8 after a 10 to
  40 minute gap, gaps over an hour rare) fits the "Any model" row, and does not fit the
  keep-alive rows for Opus 5.5 and Sonnet 5.5 (those need 1 or 2 gaps in 20, none over about
  half an hour).
- Change: one clause added to the explanation saying keep-alive can be cheaper on some
  models and is a different design. Stem, options and answer unchanged.
- Page: about-claude/models/optimizing-for-cost-and-intelligence, "Pick the cache duration".
- Residual risk: on the Fable models the page prefers keep-alive for pauses of minutes, so a
  reader who knows that row may look for a keep-alive option. The question does not name a
  model, by the no-dated-ids rule.

### e-019 (6.2, effort sweep on a routing step)
- What was wrong: the explanation rules out a very small `max_tokens` because the response
  can end during thinking, but the stem never said thinking was on. The Reducing latency
  page says a hard `max_tokens` cap suits short-answer responses, so without that fact the
  cap option was defensible.
- Change: stem now says "a small Claude model whose thinking is on by default".
- Pages: build-with-claude/effort (thinking counts toward `max_tokens`; effort is the main
  control for thinking and latency), about-claude/models/optimizing-for-cost-and-intelligence
  ("a response can end before any text").

### e-026 (7.1, hook bypassed through Bash)
- What was wrong: the keyed option said `Edit` deny rules "also cover file commands in Bash"
  and the stem asked which control "closes this gap". The docs say the rules block "some of
  those commands": they can apply to file commands Claude Code recognises (`cat`, `head`,
  `tail`, `sed`, `tee`) and to redirection targets, in Bash commands it can analyse.
- Change: option reworded to "also apply to recognised file commands"; stem asks which
  control "best addresses this gap"; explanation says "can also apply ... in commands it can
  analyse". Answer unchanged.
- Pages: code hooks-guide (protected files section), code permissions ("Read and Edit deny
  rules apply to ...").

### e-043 (7.2, OWASP Excessive Agency) - writer's flag
- What was wrong: the explanation stated that Excessive Agency "comes from too much
  functionality, too much permission and too much autonomy" as the OWASP definition. The
  only OWASP URL in the index (genai.owasp.org/llm-top-10/) lists the ten entry names with
  one-line truncated summaries; the detail page for LLM06 is not in the index, so I could
  not verify that definition.
- Change: explanation rewritten to rest on the stem's three findings and on the entry names
  the page does show (Improper Output Handling, Unbounded Consumption, System Prompt
  Leakage, Excessive Agency). Stem, options and answer unchanged. The stem's only claim
  about the document is that an entry called Excessive Agency exists, which the page shows
  (LLM06:2025).

## Flagged by the writer, checked, not changed

### e-046 (7.2, NIST AI RMF) - judgement, ref changed
- I could read the Generative AI Profile (NIST AI 600-1) after extracting its text. It
  supports the question: the profile is organised by the govern, map, measure and manage
  functions; GOVERN 1.5 calls for ongoing monitoring and periodic review with defined roles
  and responsibilities; GOVERN 2.1 for documented roles for mapping, measuring and managing
  risk; MEASURE 2.7 action MS-2.7-007 says to perform AI red-teaming against attacks
  including prompt injection; MS-2.7-009 says to regularly assess and verify that security
  measures remain effective.
- The framework landing page the question cited does not name the four functions, so `ref`
  now points to the profile PDF (in extra.txt). Text unchanged; check stays "judgement"
  because the programme design is a judgement the document supports without prescribing.

## Skill fit

### e-012: suggest_task 1.4 (filed under 6.1)
- The tested point is appending a system-role message in `messages` instead of editing
  `system`, so the cached prefix survives. BLUEPRINT 1.4 names this directly: "cache-safe
  instruction changes mid-conversation". The cost framing borders 6.1 (caching strategy),
  but the technique is the one 1.4 lists. Content confirmed against
  build-with-claude/prompt-caching.

### e-024 (6.2) and e-031 (7.1): not flagged
- e-024 is a mid-conversation effort change that broke the cache and slowed turns. 6.2 names
  effort-level tuning and cache checkpointing, and the evidence is latency. It borders 1.4
  but is not a clear misfit.
- e-031 is a `reasoning_extraction` refusal after a migration. 7.1 names refusal handling
  and safety fallbacks; it borders 4.1 and 2.3 but is not a clear misfit.

## Other notes

- e-039 (judgement): `ref` changed from "Security risks and sandbox boundaries" to "Secure
  your Managed Agents deployment", whose untrusted-input table covers memory stores
  ("later sessions read saved text as trusted memory", attach as `read_only`). Text
  unchanged.
- e-041: the cited MCP page is the 2025-11-25 version, which states "MUST NOT use sessions
  for authentication". The 2026-07-28 version words it as "MUST NOT treat possession of a
  state handle as authentication"; token passthrough is forbidden in both. The question
  holds under either; ref left on the version whose wording it uses.
- e-018: the stem says the request configuration "includes" `disable_parallel_tool_use`.
  The docs place it inside `tool_choice`, not at the top level. The stem does not say
  top-level, so it was left as is.
- e-056: correct as written. One edge the question does not raise: organisations enrolled
  in Access Transparency can see some events from before the Compliance API was enabled.
- The NIST landing page in the cache describes a draft "RMF 2.0" dated December 2026. No
  question depends on it.
