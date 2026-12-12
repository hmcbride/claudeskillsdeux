# CCAR-P practice

A practice app for the Claude Certified Architect - Professional exam (exam
code CCARP). Unofficial: the questions were written for this app, not taken
from the exam, and they have not been independently reviewed. Check anything
that looks off against the documentation linked under each explanation.

## What is in it

- `index.html`: the app. Plain HTML, CSS and JavaScript in one file, written
  from scratch for this project. No frameworks, no build step, no network
  requests. It is the same file as in `ccar-f-drill`; only the data differs.
- `data.js`: the exam's blueprint and 300 questions, in the format the app
  reads (`window.DRILL_DATA`).

The blueprint follows the official exam guide, version 1.1 (effective 7
December 2026):

| Domain | Weight | Questions |
|---|---|---|
| 1. Solution Design and Architecture | 18% | 54 |
| 2. Claude Models, Prompting, and Context Engineering | 13% | 39 |
| 3. Integration | 21% | 63 |
| 4. Evaluation, Testing, and Optimization | 17% | 51 |
| 5. Governance, Safety, and Risk Management | 16% | 48 |
| 6. Stakeholder Communication and Lifecycle Management | 7% | 21 |
| 7. Developer Productivity and Operational Enablement | 8% | 24 |

- 300 questions across the guide's 39 objectives, six to nine per objective.
- The exam says each item states how many responses to select: 30 questions
  here are select-two, the rest have one answer.
- The mock exam is 70 questions in 120 minutes, drawn by domain weight. (On
  the real exam 10 of the 70 are unscored; here all 70 count.)
- Each explanation links one to three pages of official documentation or
  Anthropic engineering guidance. The links need a network connection; the app
  does not.

## How the questions were written

On 12 December 2026, from the exam guide's objectives and sample items, with
facts checked against the current documentation. Where the product changes
quickly (model versions, prices, which feature is on which cloud surface),
questions state the relevant fact in the scenario and avoid naming versions.

## Run it

Any static file server works:

    python3 -m http.server 8081 --bind 127.0.0.1

Then open http://localhost:8081. With Docker: `docker compose up -d`.

Progress is saved in the browser, per address, and can be exported and
imported from the Progress view.
