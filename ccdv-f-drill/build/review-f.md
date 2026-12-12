# Review log: q-f.json

28 questions reviewed. 15 confirmed, 7 corrected, 6 judgement, 0 unconfirmed.

## Corrected

Six corrections share one cause. On current models a non-default `temperature` returns a 400 error
(Thinking page, "Sampling parameters": https://platform.claude.com/docs/en/build-with-claude/thinking),
so options and explanations that offered "lower/raise the temperature" described a setting that is no
longer available. Each was replaced with another plausible wrong option; answers are unchanged.

| id | What was wrong | What changed | Page that settles the answer |
| --- | --- | --- | --- |
| f-008 | Wrong option ran the judge at a high temperature. | Option now keeps the most favourable of several judge runs; explanation sentence updated. | Define success criteria and build evaluations |
| f-009 | Wrong option lowered the product's temperature. | Option now tightens the product's output format; explanation sentence updated. | Define success criteria and build evaluations |
| f-013 | Stem and a wrong option had a colleague lowering the temperature. | Colleague now proposes a "do not guess" instruction; option and explanation updated to match. | Compaction |
| f-016 | Wrong option lowered the temperature. | Option now moves to a larger model; explanation clause updated. | Prompting best practices |
| f-018 | Wrong option set the temperature to zero. | Option now tells Claude in capitals to be accurate; explanation clause updated. | Reduce hallucinations |
| f-019 | Wrong option raised the temperature. | Option now supplies the documents twice; explanation clause updated. | Reduce hallucinations; Define success criteria and build evaluations |
| f-027 | Stem treated UUIDs as the opaque identifier, but the docs name UUIDs as an example of stable identifiers a tool should return. | Stem and two wrong options now say "record ids"/"ids"; tested point and answer unchanged. | Define tools ("Design tool responses to return only high-signal information") |

## Unconfirmed

None.

## Judgement (closest guidance, nothing contradicts)

- f-002 fixed workflow for audited steps: Prompting best practices, "Chain complex prompts".
- f-003 agent with a turn limit: How the agent loop works (turns and budget).
- f-004 acceptance criteria and a cap on rounds: Define outcomes (rubric, grader, `max_iterations`).
- f-010 assert on tool calls over several runs: Test plugins with evals (tool-call graders, repeated runs).
- f-015 fresh session from checklist and git: Prompting best practices, "Workflows across multiple context windows". The line "each compaction summarises a summary" is not stated in the docs.
- f-028 approve only consequential calls and show the input: Handle approvals and user input; Configure permissions.

## Notes

- Human-label calibration of an LLM judge (f-008) is not spelled out in the docs; the page says only to test an LLM grader for reliability before scaling. The answer was left as written.
- Four questions (f-002, f-004, f-017, f-024) have the correct option tied for longest with a wrong one; this was already so and was left alone.
- The file is now written with standard two-space JSON indentation.
