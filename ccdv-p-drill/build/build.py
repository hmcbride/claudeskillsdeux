#!/usr/bin/env python3
"""Check the question files and build ../index.html from shell.html.

Usage: python3 build.py
"""
import collections
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECT = {
    "1.1": 13, "1.2": 13, "1.3": 12, "1.4": 13,
    "2.1": 15, "2.2": 15, "2.3": 15, "2.4": 15,
    "3.1": 12, "3.2": 12, "3.3": 12,
    "4.1": 15, "4.2": 15,
    "5.1": 12, "5.2": 12, "5.3": 12,
    "6.1": 12, "6.2": 12,
    "7.1": 11, "7.2": 11, "7.3": 11,
    "8.1": 8, "8.2": 7, "8.3": 7, "8.4": 8,
}
KEYS = {"id", "scenario", "domain", "task", "type", "stem", "options", "answer", "explanation"}

KNOWN_URLS = set()
for idx in glob.glob(os.path.join(HERE, "refs", "*.txt")):
    import re
    KNOWN_URLS |= set(re.findall(r"https://[^\s)\]]+", open(idx, encoding="utf-8").read()))
CHECKS = ("confirmed", "corrected", "judgement", "unconfirmed")

bank, problems, warnings, dropped = [], [], [], []
for path in sorted(glob.glob(os.path.join(HERE, "q-*.json"))):
    name = os.path.basename(path)
    try:
        items = json.load(open(path, encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        problems.append(f"{name}: does not parse: {exc}")
        continue
    for q in items:
        qid = q.get("id", "?")
        missing = KEYS - set(q)
        if missing:
            problems.append(f"{qid}: missing {sorted(missing)}")
            continue
        n_opt = 5 if q["type"] == "multi" else 4
        n_ans = 2 if q["type"] == "multi" else 1
        if q["type"] not in ("single", "multi"):
            problems.append(f"{qid}: type {q['type']!r}")
        if len(q["options"]) != n_opt or len(set(q["options"])) != n_opt:
            problems.append(f"{qid}: needs {n_opt} distinct options")
        if len(set(q["answer"])) != n_ans or not all(isinstance(a, int) and 0 <= a < len(q["options"]) for a in q["answer"]):
            problems.append(f"{qid}: bad answer {q['answer']}")
        if q["task"] not in EXPECT or str(q["domain"]) != q["task"][0]:
            problems.append(f"{qid}: task/domain {q['task']}/{q['domain']}")
        if q["scenario"] not in range(1, 8):
            problems.append(f"{qid}: scenario {q['scenario']}")
        if not q["stem"].strip() or not q["explanation"].strip():
            problems.append(f"{qid}: empty stem or explanation")
        # Give-away check: the right answer should not stand out by length.
        lens = [len(o) for o in q["options"]]
        right = [lens[a] for a in q["answer"] if 0 <= a < len(lens)]
        wrong = [l for i, l in enumerate(lens) if i not in q["answer"]]
        if right and wrong and (min(right) > max(wrong) + 12 or max(lens) - min(lens) > 45):
            warnings.append(f"{qid}: option lengths {lens}, answer {q['answer']}")
        if q.get("check") not in CHECKS:
            problems.append(f"{qid}: check {q.get('check')!r}")
        for key in ("ref", "ref2"):
            r = q.get(key)
            if r is None and key == "ref2":
                continue
            if not isinstance(r, dict) or not r.get("title") or r.get("url", "") + ".md" not in KNOWN_URLS and r.get("url") not in KNOWN_URLS:
                problems.append(f"{qid}: {key} missing or not an indexed docs page: {r}")
        if "\u2014" in json.dumps(q):
            warnings.append(f"{qid}: contains an em dash")
        bank.append({k: q[k] for k in ("id", "scenario", "domain", "task", "type", "stem", "options", "answer", "explanation", "ref", "ref2", "check") if k in q})

ids = collections.Counter(q["id"] for q in bank)
problems += [f"duplicate id {i}" for i, n in ids.items() if n > 1]
stems = collections.Counter(q["stem"].strip().lower() for q in bank)
problems += [f"duplicate stem: {s[:60]}" for s, n in stems.items() if n > 1]
per_task = collections.Counter(q["task"] for q in bank)
for task, want in EXPECT.items():
    if per_task[task] != want:
        problems.append(f"task {task}: {per_task[task]} questions, expected {want}")

print("checks:", dict(collections.Counter(q.get("check") for q in bank)))
print(f"{len(bank)} questions; multi: {sum(q['type'] == 'multi' for q in bank)}")
print("per domain:", dict(sorted(collections.Counter(q["domain"] for q in bank).items())))
print("per scenario:", dict(sorted(collections.Counter(q["scenario"] for q in bank).items())))
for w in warnings:
    print("warn:", w)
if problems:
    print("\n".join("PROBLEM: " + p for p in problems))
    sys.exit(1)

shell = open(os.path.join(HERE, "shell.html"), encoding="utf-8").read()
marker = "/*__BANK__*/[]"
assert shell.count(marker) == 1
# "</" is escaped so no question text can close the script element.
data = json.dumps(bank, ensure_ascii=False).replace("</", "<\\/")
out = os.path.join(HERE, "..", "index.html")
open(out, "w", encoding="utf-8").write(shell.replace(marker, data))
print("wrote", os.path.normpath(out))
