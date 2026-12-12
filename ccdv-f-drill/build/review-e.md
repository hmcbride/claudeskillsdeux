# Review log: q-e.json

48 questions. 36 confirmed, 4 corrected, 8 judgement, 0 unconfirmed.
Pages read are cached in refs/pages-e/.

## Corrected

### e-036 (tool_choice, forced tool)
- Wrong: the question assumed that forcing a tool with tool_choice on every turn simply
  makes Claude invent a call. The docs say the newest models (the current Fable, Mythos,
  Opus and Sonnet releases) reject `tool_choice` of type `any` or `tool` with a 400 error;
  only `auto` and `none` are accepted. Some other models still accept forcing.
- Changed: stem, all four options and the explanation. It now tests the documented
  replacement: `auto` plus `strict: true` on the tool and prompt guidance on when to call
  it. Answer position unchanged (first option).
- Pages: Define tools, section "Forcing tool use"
  (https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) and the
  Claude Sonnet 5.5 migration guide, section "Forced tool use is not supported"
  (https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide).

### e-030 (tool design)
- Wrong: the answer was to split one `admin` tool into separate tools. The docs advise
  the opposite: consolidate related operations into fewer tools, with a single tool that
  takes an `action` parameter.
- Changed: the correct option is now "Make `action` an enum and give the payload a typed
  schema with clear descriptions", and the explanation was rewritten to match. Stem and
  the three wrong options are unchanged.
- Page: Define tools, "Best practices for tool definitions"
  (https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools).

### e-035 (tool_choice none)
- Wrong: the explanation described `any` and a named tool only as settings that demand a
  call. On the newest models both are rejected with a 400 error.
- Changed: explanation only. The answer (`none`) is confirmed.
- Page: Define tools, "Forcing tool use".

### e-016 (enum in a schema)
- Wrong: the explanation said an enum means "the variation cannot occur". The docs say
  structured outputs do not guarantee the capitalisation of enum values and recommend
  comparing case-insensitively.
- Changed: explanation only.
- Page: Structured outputs, "Invalid outputs", "Enum value casing"
  (https://platform.claude.com/docs/en/build-with-claude/structured-outputs).

## Unconfirmed

None.

## Notes on questions left as they are

- e-015 (prefill): confirmed. Prompting best practices, "Migrating away from prefilled
  responses", says a prefilled last assistant turn returns a 400 error from the 4.6
  generation onward and names structured outputs or format instructions as the
  replacement. The Sonnet 5.5 migration guide says the same.
- e-011, e-027, e-028, e-029, e-032: each has a wrong option that forces a tool with
  tool_choice. The stated reasons are still correct, so they are unchanged, but on the
  newest models those options would also fail with a 400 error.
- e-040: the Sampling distractor is still described correctly, but the current MCP
  specification (2026-07-28) marks Sampling as deprecated.
- e-038: `disable_parallel_tool_use` is set inside the `tool_choice` object, not at the
  top level of the request. The option wording does not say otherwise.
- Judgement (docs discuss but do not state a rule): e-003, e-006, e-013, e-014, e-023,
  e-031, e-046, e-048.
