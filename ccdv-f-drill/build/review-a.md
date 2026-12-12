# Review log: q-a.json

30 questions reviewed (20 skipped ids left untouched). Result: 22 confirmed, 7 corrected, 1 judgement, 0 unconfirmed.
Pages read are cached in refs/pages-a/.

## Corrected

### a-015 (streaming, dropped stream)
- Wrong: the answer said the only course is to send the request again and replace the partial text, and the explanation said a dropped stream cannot be continued.
- Changed: the correct option is now "Send a new request with the partial text and an instruction to continue."; the explanation describes the documented recovery (keep the received text, new request, on current models the partial reply goes in a user message with an instruction to continue).
- Page: https://platform.claude.com/docs/en/build-with-claude/streaming (Error recovery)

### a-001 (statelessness)
- Wrong: a distractor and the explanation said passing a previous response id cannot restore context. The beta message threads feature does exactly that (`thread` with `previous_message_id`).
- Changed: replaced that distractor with one about reusing an API key; explanation now says the API is stateless by default.
- Pages: https://platform.claude.com/docs/en/build-with-claude/working-with-messages and https://platform.claude.com/docs/en/build-with-claude/message-threads

### a-003 (system role in messages)
- Wrong: the explanation said the first entry in `messages` must be a user turn and implied a `system` role is never valid in `messages`. Current models accept a mid-conversation `system` message; it only cannot be the first entry.
- Changed: explanation only. Stem, options and answer stand (a first-entry system message is still a 400, and the fix is still the top-level `system` parameter).
- Page: https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages (Limitations)

### a-028 (citations)
- Wrong: a distractor relied on lowering temperature. API version 2026-10-21 removes `temperature`, `top_p` and `top_k` (a request sending them returns a 400).
- Changed: distractor replaced with "Enable thinking so that the model checks every claim before it answers."; explanation adjusted to match.
- Pages: https://platform.claude.com/docs/en/build-with-claude/citations (answer); https://platform.claude.com/docs/en/api/versioning (removed parameter)

### a-045 (Bedrock client)
- Wrong: the explanation said Bedrock needs AWS request signing. The docs also allow a Bedrock bearer token that needs no signing.
- Changed: explanation only; now says Bedrock authenticates with AWS credentials or a Bedrock bearer token, not an Anthropic API key header.
- Page: https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock (Authentication)

### a-042 (Bedrock model ids)
- Wrong: the explanation said each platform has its own model identifiers. On Google Cloud, Claude 4.6 and later models use their Claude API ids.
- Changed: explanation only; the claim is now made for Bedrock alone (ids carry a provider prefix).
- Page: https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock (Supported models)

### a-004 (stop sequences)
- Wrong: the explanation claimed the matched stop sequence text is left out of the output. None of the pages read states this.
- Changed: explanation only; it now rests on the documented `stop_sequence` response field.
- Page: https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons (stop_sequence)

## Unconfirmed

None.

## Notes for the editor

- Naming: the docs no longer call the Google platform "Vertex AI". It is "Claude Models on Google Cloud (Google managed)", running on Google Cloud's Agent Platform; the SDK client is still `AnthropicVertex`. Questions a-044, a-047 and a-049 keep "Vertex AI" because SPEC.md task 2.5 uses that name. Their facts hold for the Google-managed offering.
- The docs now also describe "Claude Platform on AWS" (Anthropic-operated, AWS Marketplace billing, limits handled in the Claude Console). a-047 and a-050 say "Amazon Bedrock" explicitly, so they stay correct, but they would not be true of that other offering.
- a-049 is marked judgement: the docs say the SDK handles the request differences and list model id and feature differences, but do not state the design rule.
