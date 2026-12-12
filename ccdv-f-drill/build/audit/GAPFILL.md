# Gap-fill brief

The practice bank was audited against the official exam guide (../exam-guide/guide.txt,
version 1.1). You will (a) write new questions for topics the guide names that the bank
does not yet cover, and (b) choose existing questions to retire so each skill ends at its
target count.

Read first:
- ../exam-guide/guide.txt: Section 5 (the skill descriptions) and Section 7 (three sample
  questions with rationale). The samples show the style and level to aim for: a concrete
  system with specific observed behaviour (events, fields, usage data, a trace), a question
  such as "Which change most directly fixes the defect?", and four options of similar
  length that are each a full, plausible engineering action.
- ../SPEC.md: output format, scenarios list and "Rules for every question" (ignore its
  "Domains and tasks" list; use the skill ids in your assignment). One exception to its
  length guidance: options may run to one or two lines like the official samples, as long
  as the four are similar in length and the correct one is not the longest.
- ../REVIEW.md, "Sources" section: the documentation indexes in ../refs/, how to download
  and read a page, and the allowed sites. Every new question must carry `ref` and `check`
  as defined there. Write only what a page you have read supports; `check` is "confirmed",
  or "judgement" where the docs discuss the point without stating a rule. Note that per
  the docs current models reject non-default `temperature`, several reject forced
  `tool_choice`, and thinking is adaptive by default; check the page before relying on any
  of these.

Your inputs (in this folder): cur-<n>.json is every current question in your domains;
gaps-<n>.json lists, per skill, the named topics with no question yet.

## New questions

Write the number of new questions per skill given in your assignment. Each must cover a
different item from that skill's gap list (choose the items most central to the guide's
description), must not repeat a situation already in cur-<n>.json, and should be built on
concrete evidence in the stem where the skill is about diagnosis (a short trace, event
sequence, error body or usage table written inline as prose or backticked text).
`domain` is the first digit of the skill id. About 1 in 8 should be multi.

## Retirements

For each skill with a retire count in your assignment, choose that many existing
questions from cur-<n>.json to retire. Prefer, in order: near-duplicates of another
question; questions peripheral to the guide's description of the skill; questions marked
`check: "judgement"` whose point is thin. Never retire a question that is the only one
covering an item the description names.

## Output (write only these two files, in the build folder one level up)

- ../q-<letter>.json: JSON array of your new questions (ids <letter>-001, ...).
- ../retire-<letter>.json: JSON array of {"id": "...", "task": "x.y", "reason": "..."}.

Check before finishing: both parse; new-question counts per skill and retire counts per
skill match the assignment; shapes follow SPEC.md rule 7; every new question has `ref`
(url without .md whose .md form is in an index file) and `check`; retired ids exist in
cur-<n>.json under the stated skill. Reply with one line: new count per skill, retire
count per skill, and how many new questions are confirmed versus judgement.
