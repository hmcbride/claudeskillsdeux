# Review log: q-b.json (45 questions, skills 2.1, 2.2, 2.3)

Result: 31 confirmed, 6 corrected, 8 judgement, 0 unconfirmed. No suggest_task flags.
No answer key changed. No reference changed. No new pages were needed; every page read
was already cached in refs/pages-b/ (refs/review-b/ is empty).

## Corrected

- b-043 (stem). The stem said canary requests arrive "several minutes apart" on the
  default cache lifetime. Several minutes need not exceed that lifetime, so the evidence
  did not force the cold-cache reading. The stem now says the requests arrive further
  apart than the default cache lifetime. Page: Prompt caching
  (build-with-claude/prompt-caching: default lifetime, refreshed on each use; caching
  improves time to first token). Still a judgement-style question on canary reading.
- b-002, b-009, b-022, b-039, b-044 (wording only). All multi-select. One correct option
  was the longest, or tied longest, of the five, against WRITE.md rule 2. The correct
  option was shortened without changing its meaning (in b-009 both correct options were
  shortened). Facts, answers and explanations are unchanged, and each was checked
  against its page: Refusals and fallback plus Streaming refusals (b-002), Claude API
  errors (b-009), Batch processing (b-022), Fable 5.2 migration guide (b-039);
  b-044 is production judgement.

## Flagged by the writer, checked and left as they were

- b-004 (HTTP 400 on Amazon Bedrock). Supported. The Bedrock page lists the MCP
  connector, Message Batches and server-side fallback under "Features not supported".
  The 400 is documented elsewhere: Fallback credit says Amazon Bedrock returns a 400 for
  the server-side-fallback beta header, and the Claude Code gateway protocol page says an
  Anthropic-format body forwarded to Bedrock gets a 400 "Extra inputs are not permitted".
  The stem says only that the batch job "cannot be created", with no status code, which
  is safe.
- b-034 (tool-list pinning, beta). Supported by the MCP connector page, section "Pin an
  MCP server's tool list (beta)": the API does not ask the server and the toolset is
  exactly the pinned entries.
- b-037 (MCP tunnels, research preview). Supported: the connector needs a publicly
  exposed HTTP server (the `url` must start with https://) and cannot use stdio; the
  tunnels page says research preview with no uptime, support or continuity commitment;
  the connector page describes client-side MCP helpers.
- b-015. Pure degradation-design judgement; the only Claude facts are the 429 and 529
  statuses. Left as judgement.
- Model generations named: b-006 (prefill rejected by Claude 4.6 and later; recovery by
  a user message asking to continue), b-011 (Claude 4.5 and earlier reject adaptive
  thinking with a 400; always-on models reject `disabled`), b-040 (dateless IDs from the
  4.6 generation are fixed snapshots; serving infrastructure can change). All match the
  Streaming, Claude API errors and Model IDs pages. b-038 and b-039 name no generation
  and match the Fable 5.2 migration guide.

## Other notes

- b-041: the docs' own example runs the other way (a model retired on Anthropic-operated
  platforms but still available on Bedrock). The page does say partner platforms set
  their own schedules and status can differ, so the question stands.
- b-020: the page says the `anthropic-ratelimit-tokens-*` headers show the most
  restrictive limit in effect; the question's reading is consistent with that.
- Skill fit: no clear misfits. b-036 (tool order and cache) and b-013 (idempotent tool
  retries) border on other skills but fit 2.3 and 2.1 well enough.
