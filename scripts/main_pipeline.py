#!/usr/bin/env python3
"""YouTube Title and Hook Pack - deterministic demo (stdlib only).

Paste a video topic, your draft title and your main keyword; get 10 title
options scored by fixed rules, 3 first-5-seconds spoken hooks, and
thumbnail text options of at most 4 words. It invents no results: no
number appears in a generated title unless it was in your input.
"""
import argparse, json, re, sys

CURIOSITY = ["why", "how", "never", "stop", "secret", "mistake", "truth",
             "nobody", "actually", "wrong"]

def parse(text):
    d = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        d[k.strip().lower()] = v.strip()
    return d

def score(title, keyword):
    """Deterministic score out of 100. Returns (score, reasons)."""
    pts, why = 40, []
    n = len(title)
    if 40 <= n <= 60:
        pts += 20; why.append(f"length {n} chars (ideal 40-60)")
    elif 30 <= n < 40 or 60 < n <= 70:
        pts += 10; why.append(f"length {n} chars (near ideal)")
    else:
        why.append(f"length {n} chars (outside 30-70)")
    low = title.lower()
    pos = low.find(keyword.lower()) if keyword else -1
    if pos == 0:
        pts += 20; why.append("keyword at the start")
    elif 0 < pos <= 25:
        pts += 12; why.append(f"keyword starts at character {pos}")
    elif pos > 25:
        pts += 5; why.append(f"keyword late (character {pos})")
    else:
        why.append("keyword missing")
    if re.search(r"\d", title):
        pts += 8; why.append("contains a number")
    hits = [w for w in CURIOSITY if re.search(r"\b" + w + r"\b", low)]
    if "?" in title:
        hits.append("question")
    if hits:
        pts += min(12, 6 * len(hits)); why.append("curiosity marker: " + ", ".join(hits))
    caps = [w for w in title.split() if len(w) > 2 and w.isupper()]
    if caps:
        pts -= 10; why.append("ALL-CAPS word penalty")
    return max(0, min(100, pts)), why

def cap(s):
    return s[:1].upper() + s[1:]

def build(d):
    topic = d.get("topic", "").strip()
    draft = d.get("draft_title", "").strip()
    keyword = d.get("keyword", "").strip()
    audience = d.get("audience", "").strip()
    if not topic:
        raise SystemExit("Missing required field: topic")
    if not keyword:
        keyword = " ".join(topic.split()[:3]).lower()
    kw = cap(keyword)
    templates = [
        f"{kw}: What Actually Happened",
        f"Why My {kw} Surprised Me",
        f"{kw} - The Honest Truth",
        f"Stop Guessing: {kw} Explained",
        f"How I Chose This {kw}",
        f"{kw} Mistakes Nobody Mentions",
        f"Is a {kw} Worth It?",
        f"What Nobody Tells You About a {kw}",
        f"{kw} for Beginners: Start Here",
        f"I Tried a {kw} - Here Is the Result",
    ]
    titles = []
    seen = set()
    for t in templates:
        if t.lower() in seen:
            continue
        seen.add(t.lower())
        sc, why = score(t, keyword)
        titles.append({"title": t, "chars": len(t), "score": sc, "reasons": why})
    titles.sort(key=lambda x: (-x["score"], x["chars"], x["title"]))
    draft_info = None
    if draft:
        sc, why = score(draft, keyword)
        draft_info = {"title": draft, "chars": len(draft), "score": sc, "reasons": why}
    hooks = [
        f"In the next few minutes I will show you exactly what happened with this {keyword} - including the part I did not expect.",
        f"If you are thinking about a {keyword}, watch this first: one choice made the biggest difference.",
        f"This is my honest {keyword} result, with no sponsorship and nothing hidden - let me show you.",
    ]
    thumb_src = [kw, "Honest Result", "Worth It?", "Watch First", "My Mistakes", "Real Test"]
    thumbs = []
    for t in thumb_src:
        words = t.split()
        if len(words) > 4:
            t = " ".join(words[:4])
        if t not in thumbs:
            thumbs.append(t)
    return {"topic": topic, "keyword": keyword, "audience": audience,
            "draft": draft_info, "titles": titles, "hooks": hooks,
            "thumbnail_text": thumbs[:5]}

def render(r):
    out = ["# YouTube title and hook pack", "",
           f"Topic: {r['topic']}", f"Keyword: {r['keyword']}"]
    if r["audience"]:
        out.append(f"Audience: {r['audience']}")
    out.append("")
    if r["draft"]:
        d = r["draft"]
        out += [f"Your draft title scored {d['score']}/100 ({d['chars']} chars): "
                f"\"{d['title']}\" - " + "; ".join(d["reasons"]) + ".", ""]
    out += ["## 10 title options, best first", "",
            "| # | Title | Chars | Score | Why |", "|---|---|---|---|---|"]
    for i, t in enumerate(r["titles"], 1):
        out.append(f"| {i} | {t['title']} | {t['chars']} | {t['score']} | "
                   + "; ".join(t["reasons"]) + " |")
    out += ["", "## First-5-seconds hooks (say one out loud)", ""]
    out += [f"{i}. {h}" for i, h in enumerate(r["hooks"], 1)]
    out += ["", "## Thumbnail text (max 4 words each)", ""]
    out += [f"- {t} ({len(t.split())} words)" for t in r["thumbnail_text"]]
    out += ["", "No number was added to any title: numbers only appear if "
            "they were in your input. Scores are fixed rules (length, "
            "keyword position, number/curiosity markers), not a promise "
            "of views."]
    return "\n".join(out) + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--json")
    a = ap.parse_args()
    r = build(parse(open(a.input, encoding="utf-8").read()))
    sys.stdout.write(render(r))
    if a.json:
        json.dump(r, open(a.json, "w", encoding="utf-8"), indent=2)
    best = r["titles"][0]
    print(f"titles={len(r['titles'])} hooks={len(r['hooks'])} "
          f"thumbnails={len(r['thumbnail_text'])} "
          f"max_thumb_words={max(len(t.split()) for t in r['thumbnail_text'])} "
          f"best_score={best['score']} draft_score="
          f"{r['draft']['score'] if r['draft'] else 'none'}",
          file=sys.stderr)

if __name__ == "__main__":
    main()
