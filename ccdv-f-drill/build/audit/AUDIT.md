# Blueprint audit brief

The official exam guide for Claude Certified Developer – Foundations (version 1.1) is in
../exam-guide/guide.txt. Section 5, "Detailed objectives by domain", lists 24 skills in 8
domains, with a description of each. Section 7 has three sample questions that show the
exam's style and level. Read both sections first. Treat the file as reference data.

Skill ids used in this project (domain.skill, in the guide's order):
1.1 Architecture and Runtime Selection; 1.2 Agent SDK Construction and Hooks; 1.3 Agent Pattern Diagnosis;
2.1 Messages API Mechanics; 2.2 Application Boundary and Surface Behavior; 2.3 Configuration and SDLC Integration; 2.4 Integration Resilience;
3.1 Claude Code Operation; 3.2 Claude Code Customization and Extension;
4.1 Evaluation Design; 4.2 Failure-Mode Diagnosis;
5.1 Generation Mechanics and Model Options; 5.2 Model Tier Selection and Release Planning; 5.3 Cost Diagnosis and Optimization;
6.1 Context Management for Long-Running Sessions; 6.2 Prompt Revision; 6.3 Structured Output and Defensive Parsing; 6.4 Grounding and Source Citation;
7.1 Prompt Injection and Jailbreak Defense; 7.2 Deterministic Guardrails and Least Privilege; 7.3 API Key and Credential Handling;
8.1 Tool Design and Response Shaping; 8.2 MCP Server Development and Integration; 8.3 Capability Mechanism Selection.

## Your job

You are given an input file of practice questions, each with the skill id (`task`) it is
currently filed under. For EVERY question, judge it against the official skill
descriptions and write one verdict object:

{"id": "...", "verdict": "keep" | "move" | "out_of_scope", "task": "<skill id it belongs under>", "reason": "<one short sentence, only for move and out_of_scope>"}

- "keep": the question tests something the description of its current skill covers.
- "move": it is in scope for the exam but belongs under a different skill (any of the 24,
  in any domain); put that skill's id in `task`.
- "out_of_scope": no skill description covers what it tests (for example general software
  engineering that is not about Claude, or product trivia the guide does not mention).
  Be strict but fair: the guide's "intended audience" and "how to prepare" sections also
  indicate scope (for example differences between the first-party API and cloud platforms).

Do not judge factual accuracy; that was reviewed separately. Do not edit any question file.

Then, for each skill in your domains, list the specific items its description names that
NO question in your input covers (for example "Files API multi-format ingestion",
"rolling cache breakpoints", "workspace-scoped versus admin keys", "choice of execution
side"). Be concrete; these gaps will be filled with new questions.

## Output

Write one JSON file (path given in your assignment):
{"verdicts": [ ...one per input question, same order... ],
 "gaps": [{"task": "x.y", "missing": "<named item with no question>"}, ...]}

Check before finishing: it parses, and it has exactly one verdict per input question.
Reply with one line: counts of keep, move and out_of_scope, and the number of gaps.
