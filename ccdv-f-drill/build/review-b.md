# Review log: q-b.json

38 questions. 31 confirmed, 3 corrected, 4 judgement, 0 unconfirmed. Pages read are cached in refs/pages-b/.

## Corrected

### b-011 (model alias changes behaviour overnight)
- What was wrong: the stem said the bot "uses a model alias that moves to the newest release", as if aliases in general track the latest model. The docs say only some earlier models have aliases, each pointing to the most recent dated snapshot for its minor version, and that current dateless model IDs are pinned snapshots, not moving pointers.
- What changed: the stem now describes an older model called through a short alias that points to its most recent dated snapshot; the correct option now says "Pin a full model ID"; the explanation states that current dateless IDs are themselves pinned snapshots.
- Page: Model IDs and versioning, https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions

### b-025 (deny rule for .env files)
- What was wrong: the explanation said a file missing from the allow list "still produces a prompt that someone can approve". The docs say file reads inside the working directory need no approval, so no prompt appears at all.
- What changed: that clause of the explanation only. Stem, options and answer are unchanged.
- Page: Configure permissions, https://code.claude.com/docs/en/permissions

### b-029 (reusable "fix issue N" prompt)
- What was wrong: the correct option named a standalone "project slash command". The docs say custom commands have been merged into skills (old `.claude/commands/` files still work), and `$ARGUMENTS` is documented as a skill substitution.
- What changed: the correct option now reads "A project skill, run as a slash command, whose body uses `$ARGUMENTS`."; the explanation says commands have been merged into skills.
- Page: Extend Claude with skills, https://code.claude.com/docs/en/skills

## Unconfirmed

None.

## Judgement (for information)

- b-007 (idempotency key on a refund tool): the docs do not discuss idempotency keys for tool handlers. Closest guidance is the SDK retrying timeouts (Claude API errors) and the `idempotentHint` tool annotation (Give Claude custom tools). Nothing contradicts the answer.
- b-012 (model id from one shared configuration source): Model deprecations covers migrating before retirement and auditing usage; the single-source practice is not stated as a rule.
- b-018 (pin the SDK version): Python SDK, Semantic versioning section, says breaking changes come with major versions; lockfiles are not mentioned.
- b-019 (config flag plus eval comparison): Model deprecations and the migration guides say to test before switching production traffic; gradual rollout by flag is not stated as a rule.

## Notes on confirmed questions

- b-016: on current docs, newer models reject `temperature`, `top_p` and `top_k` with a 400, which matches the stem. The newest API version removes those parameters for every model, so the scenario holds for a client on the older API version.
- b-003, b-016: "unknown or missing model is a 404" is supported for retired models by Model deprecations (404 `not_found_error`).
