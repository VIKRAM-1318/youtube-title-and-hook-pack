#!/usr/bin/env python3
"""Independent validator: re-derives scores and checks every hard rule."""
import argparse, json, re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from main_pipeline import parse, score

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    raw = open(a.input, encoding="utf-8").read()
    d, r = parse(raw), json.load(open(a.json, encoding="utf-8"))
    errors = []
    if len(r["titles"]) != 10:
        errors.append(f"expected 10 titles, got {len(r['titles'])}")
    if len(r["hooks"]) != 3:
        errors.append(f"expected 3 hooks, got {len(r['hooks'])}")
    for t in r["thumbnail_text"]:
        if len(t.split()) > 4:
            errors.append(f"thumbnail text over 4 words: {t}")
    input_numbers = set(re.findall(r"\d+", raw))
    for t in r["titles"]:
        sc, _ = score(t["title"], r["keyword"])
        if sc != t["score"]:
            errors.append(f"score mismatch for {t['title']}: {sc} != {t['score']}")
        if t["chars"] != len(t["title"]):
            errors.append(f"char count mismatch for {t['title']}")
        for num in re.findall(r"\d+", t["title"]):
            if num not in input_numbers:
                errors.append(f"invented number {num} in title: {t['title']}")
    scores = [t["score"] for t in r["titles"]]
    if scores != sorted(scores, reverse=True):
        errors.append("titles not sorted best-first")
    print(f"validator: {len(errors)} errors")
    for e in errors:
        print("ERROR:", e)
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
