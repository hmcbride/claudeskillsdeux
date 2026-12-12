# CCAR-F practice

A practice app for the Claude Certified Architect - Foundations exam (exam
code CCARF). Unofficial: the questions were written for this app, not taken
from the exam, and they have not been independently reviewed. Check anything
that looks off against the documentation linked under each explanation.

## What is in it

- `index.html`: the app. Plain HTML, CSS and JavaScript in one file, written
  from scratch for this project. No frameworks, no build step, no network
  requests.
- `data.js`: the exam's blueprint and 300 questions, in the format the app
  reads (`window.DRILL_DATA`).

The blueprint follows the official exam guide, version 1.2 (December 2026):

| Domain | Weight | Questions |
|---|---|---|
| 1. Agentic Architecture & Orchestration | 27% | 81 |
| 2. Tool Design & MCP Integration | 18% | 54 |
| 3. Claude Code Configuration & Workflows | 20% | 60 |
| 4. Prompt Engineering & Structured Output | 20% | 60 |
| 5. Context Management & Reliability | 15% | 45 |

- Every question has one correct answer and three distractors, as on the exam.
- Each question is set in one of the guide's six scenarios (45 to 56 each).
- The mock exam is 60 questions in 120 minutes, drawn from 4 scenarios chosen
  at random, as the guide describes.
- Each explanation links one to three pages of official documentation. The
  links need a network connection; the app does not.

## How the questions were written

On 12 December 2026, from the exam guide's task statements, scenarios, scope
lists and sample items, with product behaviour checked against the current
documentation. Where the guide and the documentation use different terms, the
questions use the guide's.

## Run it

Any static file server works:

    python3 -m http.server 8080 --bind 127.0.0.1

Then open http://localhost:8080. With Docker: `docker compose up -d`.

Progress is saved in the browser, per address, and can be exported and
imported from the Progress view.
