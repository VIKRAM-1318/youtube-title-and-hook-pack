# YouTube Title and Hook Pack

Paste your video topic, draft title and main keyword and get back **10
title options scored by fixed rules**, **3 first-5-seconds hooks**, and
**thumbnail text of at most 4 words**.

Free skill by **Vikram R** (GitHub:
[VIKRAM-1318](https://github.com/VIKRAM-1318)). Nothing to install:
paste text in, get a finished pack back.
Agensi: https://agensi.io/skills/youtube-title-and-hook-pack
GitHub: https://github.com/VIKRAM-1318/youtube-title-and-hook-pack

## The problem

Most small-channel titles fail on mechanics, not ideas: too short to
carry the keyword, the keyword buried at the end, or ALL-CAPS shouting.
And the first 5 seconds decide whether the click was wasted. This pack
scores the mechanics openly, so you can fix the title before publishing
instead of guessing after.

## Before / after (real verified sample)

Before — fictional sample (`sample_data/sample_input.txt`):

```text
topic: I tested a budget desk setup for one week
draft_title: My Desk Setup Tour 2026
keyword: budget desk setup
audience: people working from home on a small budget
```

After — verified dry run (full text: `sample_data/expected_output.md`):
your draft scores **48/100** (23 chars, keyword missing). Best of the 10
options: "Budget desk setup: What Actually Happened" — 41 chars,
**86/100** (ideal length, keyword at the start, curiosity marker). Plus
3 spoken hooks and 5 thumbnail options, longest 3 words. An independent
validator re-derives every score and fails on invented numbers or
thumbnail text over 4 words: **0 errors**.

## Run it

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/yt.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/yt.json
```

Python 3 standard library only. Sample data is fictional and labelled.
Scores are fixed rules, not a promise of views.

## License

MIT — see `LICENSE`.
