# Question-writing brief: Claude Certified Developer – Foundations (CCDV-F) practice bank

You are writing practice questions for an unofficial drill tool. The exam tests a developer's
practical judgement when building applications with Claude: the Claude API and SDKs, streaming,
tools and MCP, agents, Claude Code, model choice and cost, prompting and structured output,
evaluation and debugging, and security.

## Output

Write ONE file: a JSON array of question objects, valid JSON, UTF-8, nothing else in the file.
Your assignment gives the file path, the id prefix, and how many questions per task.

Each object:

```json
{"id": "a-001", "scenario": 2, "domain": 2, "task": "2.2", "type": "single",
 "stem": "...", "options": ["...", "...", "...", "..."], "answer": [0],
 "explanation": "..."}
```

- `id`: your prefix, a hyphen, a three-digit number, unique.
- `scenario`: 1 to 7 from the list below; pick the one the situation fits best.
- `domain`: integer, the first digit of `task`.
- `task`: one of the task ids below, exactly as written.
- `type`: "single" (exactly 4 options, `answer` has 1 index) or "multi" (exactly 5 options,
  `answer` has exactly 2 indexes, and the stem ends with "(Select TWO.)"). About 1 in 8
  questions should be multi.
- `answer`: zero-based indexes into `options`. The app shuffles options when it shows them,
  so the position does not matter, but vary it anyway.
- No markdown. Backticks around a code identifier are allowed and render as code.

## Scenarios

1. Production Claude Chat Application: a customer-facing chat product on the Messages API with conversation history, system prompts and usage limits.
2. Streaming and Tool-Use Integration: a backend service that streams responses to a web client and lets Claude call the company's internal functions.
3. Custom MCP Tool Server: a team builds and operates an MCP server exposing internal data and actions to Claude clients.
4. Model Selection and Cost Routing: a platform team routes requests between models and controls spend with caching, batching and token budgets.
5. Agent Evaluation and Testing Harness: a team builds evals, regression tests and tracing for an agent before and after release.
6. Prompt Injection Defense Layer: an application that processes untrusted documents, web pages and user input and must resist manipulation and data leakage.
7. Claude Code in a Development Team: a team uses Claude Code day to day and in CI, with shared configuration.

## Domains and tasks

1. Agents and Workflows
   - 1.1 Workflow or agent: when a fixed pipeline, prompt chain or router beats an autonomous agent, and the reverse
   - 1.2 Agentic loop and stop_reason: the request/tool_use/tool_result loop, stop reasons, loop termination, turn limits
   - 1.3 Agent SDK and subagents: Claude Agent SDK, subagent definitions, what context a subagent gets, orchestration
   - 1.4 Agent memory, context and deployment: long-running agents, memory files, compaction, self-hosted versus hosted
2. Applications and Integration
   - 2.1 Messages API mechanics: roles, system prompt, message history, max_tokens, stop sequences, usage fields, statelessness
   - 2.2 Streaming: server-sent events, event types, partial tool input, handling interruptions and errors mid-stream
   - 2.3 Vision, files and extended thinking: image and PDF input, thinking blocks and how to handle them in history
   - 2.4 Prompt caching and Message Batches: cache breakpoints, what invalidates a cache, batch trade-offs, custom_id
   - 2.5 Platforms and SDKs: Anthropic API versus Amazon Bedrock and Google Vertex AI, official SDKs, model ids, feature availability
   - 2.6 Engineering practice: HTTP errors (400, 401, 429, 500, 529), retries with backoff, timeouts, idempotency, async, rate limits
   - 2.7 Application configuration: pinning model versions, environment configuration, deprecations, settings files
3. Claude Code
   - 3.1 CLAUDE.md, rules and settings: memory file hierarchy, imports, path-scoped rules, settings.json, permissions
   - 3.2 Skills, commands and subagents: when each fits, descriptions, arguments
   - 3.3 Sessions, headless mode and CI: resume, print mode, output formats, allowed tools, hooks in automation
4. Evaluation, Testing and Debugging
   - 4.1 Eval sets and grading: building test sets, code-based versus model-based grading, regression checks
   - 4.2 Error types and recovery: classifying failures, retry or not, fallbacks, partial results
   - 4.3 Tracing failures: telling an integration bug from a model-output problem, logging requests, reproducing
5. Model Selection and Optimization
   - 5.1 LLM fundamentals: tokens, context window, temperature and sampling, non-determinism, knowledge cutoff
   - 5.2 Choosing a model: quality, latency and cost trade-offs between larger and smaller models, routing
   - 5.3 Thinking and effort: when extended or adaptive thinking helps, its cost and latency
   - 5.4 Cost and token budgeting: counting tokens, max_tokens, caching, batching, trimming context
6. Prompt and Context Engineering
   - 6.1 Prompt principles: clear instructions, examples, XML tags, role and system prompts, long-document placement
   - 6.2 Structured output and parsing: tool-based JSON, schemas, validation, defensive parsing, retry with the error
   - 6.3 Context management: windowing, summarising, compaction, isolating work in subagents, stale context
7. Security and Safety
   - 7.1 Prompt injection and untrusted input: separating instructions from data, indirect injection through tools and documents
   - 7.2 Guardrails, hooks and least privilege: pre/post tool hooks, permission scoping, human approval for risky actions
   - 7.3 Secrets, PII and data leakage: API key handling, redaction, logging, what reaches the model
8. Tools and MCP
   - 8.1 Tool definitions: names, descriptions, input schemas, when a description is the fix
   - 8.2 tool_choice and tool errors: auto, any, named tool, none; is_error; structured errors; parallel tool calls
   - 8.3 MCP servers: tools, resources and prompts; stdio versus HTTP transports; authentication; scopes
   - 8.4 Choosing the mechanism: built-in or server tools, custom tools, Skills, or an MCP server

## Rules for every question

1. A concrete production situation with a specific symptom or requirement, then a question such
   as "What should you do?" or "What is the most likely cause?". One to four sentences.
2. All options about the same length (within roughly 15 characters of each other) and the same
   level of detail. The correct option must NOT be the longest or the most hedged.
3. Exactly one best answer (or exactly two for multi). Every wrong option must be something a
   competent engineer might genuinely choose: usually a sound technique used in the wrong
   place. No joke options, no "all of the above".
4. Explanation: two to four sentences saying why the answer is right and why the others fall
   short. Never refer to options by letter or position.
5. Accuracy matters more than cleverness. Only test behaviour you are confident is true of the
   current Claude API, Agent SDK, Claude Code and MCP. If the `claude-api` skill is available
   to you, load it and check API facts against it. Do NOT quote prices, exact rate limits,
   exact context-window sizes, or specific dated model ids; test the principle instead
   (for example "a smaller, faster model" and "the most capable model").
6. Plain British English. No em dashes. No two questions that test the same point with the
   same situation. Spread questions across the scenarios that fit.
7. Before you finish, run a check on your file: it parses as JSON, the count per task matches
   your assignment, every single has 4 options and 1 answer, every multi has 5 options and 2
   answers, ids are unique. Fix anything that fails, then report the counts in one short line.

## Style example

```json
{"id": "x-001", "scenario": 2, "domain": 8, "task": "8.2", "type": "single",
 "stem": "A routing step must send each question to exactly one of three tools. Sometimes Claude replies in text instead of calling one. What setting fits?",
 "options": ["tool_choice 'any', so Claude must call one of the three tools and decides which.",
             "tool_choice naming the middle tool, since that tool suits most of the questions.",
             "tool_choice 'auto', plus an instruction saying it must always call one of the tools.",
             "tool_choice 'none', asking Claude to name the right tool in its text reply instead."],
 "answer": [0],
 "explanation": "'any' guarantees a tool call while leaving the choice of route to Claude. Naming one tool removes the choice. 'auto' with an instruction is still optional. 'none' turns a structured decision into text you have to parse."}
```
