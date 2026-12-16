#!/usr/bin/env python3
"""Checks content.json: structure, counts, answers, duplicates, and that every
number used in a question's correct option or 'why' appears in the handbook text."""
import json, re, sys, collections

import os
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "permit.content.json")
print("loading", os.path.abspath(BASE))
HB = "/Users/davon/Documents/driver-license/handbook/handbook-text.txt"
errors, warns = [], []
def err(m): errors.append(m)

try:
    d = json.load(open(BASE, encoding="utf-8"))
except Exception as e:
    print("INVALID JSON:", e); sys.exit(1)

raw = open(HB, encoding="utf-8").read().lower()
raw = re.sub(r"\s+", " ", raw)
words = {"one":"1","two":"2","three":"3","four":"4","five":"5","six":"6","seven":"7","eight":"8","nine":"9","ten":"10","twelve":"12"}
conv = raw
for w, n in words.items():
    conv = re.sub(r"\b%s\b" % w, n, conv)
hay = raw + " || " + conv

NUM = re.compile(r"\$?\d[\d,]*(?:\.\d+)?(?:½)?")
UNIT = re.compile(r"(\$?\d[\d,]*(?:\.\d+)?½?)\s*(feet|foot|mph|seconds?|inches|inch|days?|months?|hours?|minutes?|pounds?|years?|%|oz|points?)\b|(\d[\d,]*(?:\.\d+)?%)")

def num_in_hb(n):
    n = n.rstrip(".,")
    return re.search(r"(?<![\d.,])" + re.escape(n) + r"(?![\d])", hay) is not None

def unit_in_hb(num, unit):
    unit = unit.lower().rstrip("s") if unit != "%" else "%"
    cand = [f"{num} {unit}", f"{num}{unit}", f"{num} {unit}s", f"{num}-{unit}", f"{num} {unit}es"]
    return any(c in hay for c in cand)

def number_check(text, where):
    t = text.lower()
    for n in NUM.findall(t):
        if not num_in_hb(n): err(f"NUMBER not in handbook: '{n}' in {where}: {text[:90]}")
    for m in UNIT.finditer(t):
        if m.group(3):
            if m.group(3) not in hay: err(f"UNIT not in handbook: '{m.group(3)}' in {where}")
            continue
        num, unit = m.group(1), m.group(2)
        # "5 to 10 mph" style: first number has no unit, skip handled by regex
        if not unit_in_hb(num, unit):
            err(f"NUM+UNIT not in handbook: '{num} {unit}' in {where}: {text[:90]}")

# structure
for k in ("title","source","test_notes","modules","pool"):
    if k not in d: err(f"missing key {k}")
if not (8 <= len(d["modules"]) <= 10): err(f"modules count {len(d['modules'])}")
if len(d["pool"]) < 100: err(f"pool too small {len(d['pool'])}")
if not any("NOT CONFIRMED" in n for n in d["test_notes"]) or not any("VERIFIED" in n for n in d["test_notes"]):
    err("test_notes need VERIFIED and NOT CONFIRMED labels")

seen = {}
pos = collections.Counter()
def check_q(q, where):
    for k in ("q","options","answer","why","ref"):
        if k not in q: err(f"{where}: missing {k}"); return
    o = q["options"]
    if not (3 <= len(o) <= 4): err(f"{where}: {len(o)} options")
    if len(set(x.strip().lower() for x in o)) != len(o): err(f"{where}: duplicate options")
    if not isinstance(q["answer"], int) or not (0 <= q["answer"] < len(o)): err(f"{where}: bad answer idx"); return
    pos[q["answer"]] += 1
    key = re.sub(r"\W+", " ", q["q"].lower()).strip()
    if key in seen: err(f"{where}: duplicate question text (also {seen[key]})")
    seen[key] = where
    if not q["ref"].strip(): err(f"{where}: empty ref")
    number_check(o[q["answer"]], where + " [answer]")
    number_check(q["why"], where + " [why]")
    number_check(q["q"], where + " [question]")

ids = []
for m in d["modules"]:
    ids.append(m["id"])
    w = f"module {m['id']}"
    if len(m["quiz"]) != 8: err(f"{w}: {len(m['quiz'])} quiz questions")
    if not (4 <= len(m["lesson"]) <= 7): err(f"{w}: {len(m['lesson'])} lesson sections")
    for i, l in enumerate(m["lesson"]):
        if not (2 <= len(l["key"]) <= 5): err(f"{w} lesson {i+1}: {len(l['key'])} key bullets")
        number_check(l["text"], f"{w} lesson {i+1} text")
        for kb in l["key"]: number_check(kb, f"{w} lesson {i+1} key")
    for i, q in enumerate(m["quiz"]): check_q(q, f"{w} quiz {i+1}")
for i, q in enumerate(d["pool"]): check_q(q, f"pool {i+1}")
if ids != sorted(set(ids)): err("module ids not unique/ordered")

print(f"modules={len(d['modules'])} quiz_total={sum(len(m['quiz']) for m in d['modules'])} pool={len(d['pool'])}")
print("answer position counts:", dict(sorted(pos.items())))
if errors:
    print(f"\nFAILED with {len(errors)} problem(s):")
    for e in errors: print(" -", e)
    sys.exit(1)
print("PASSED")
