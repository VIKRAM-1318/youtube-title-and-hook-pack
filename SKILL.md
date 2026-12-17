---
name: youtube-title-and-hook-pack
description: Paste a video topic, your draft title and your main keyword; get back 10 title options each scored by fixed rules (length in characters, keyword position, number and curiosity markers), 3 first-5-seconds spoken hooks, and thumbnail text options of at most 4 words. No number is added to a title unless it was in your input.
when_to_use: When the user is about to publish a YouTube video (or Short) and pastes the topic and a draft title and wants stronger title options, an opening hook, and short thumbnail text.
allowed-tools: []
version: 1.0.0
---

# YouTube Title and Hook Pack

## What it does

Paste your video topic, your draft title, and your main keyword and get
back **10 title options scored out of 100 by fixed rules**, **3 spoken
hooks for the first 5 seconds**, and **thumbnail text options of at most
4 words each**. Your own draft is scored too, so you can see exactly why
it is weak or strong.

## Who it's for

YouTubers and Shorts creators who finish the video and then stare at the
title box: small channels, beginners, and anyone whose titles are either
too vague or stuffed with caps. Nothing to install, no account: paste
text in, get the pack back in about two minutes.

## How to use it

```text
topic: <what the video is about, one line>
draft_title: <your current title>
keyword: <the phrase viewers would search>
audience: <who it is for, optional>
```

## Gated stages

1. **Stage 1 — intake.** Confirm topic and keyword. If the keyword is
   missing, derive it from the first words of the topic and mark it
   `[ASSUMPTION]`. Never invent results, view counts, or claims about
   the video.
2. **Stage 2 — titles.** Write 10 options from different angles
   (result, mistake, question, beginner, honest-truth). Score each with
   the fixed rules below and sort best first. Only proceed when all 10
   are scored with character counts.
3. **Stage 3 — hooks and thumbnail.** Write 3 hooks that can be spoken
   in about 5 seconds and 5 thumbnail options of at most 4 words. The
   thumbnail must not repeat the whole title.

## Scoring rules (deterministic)

Start at 40. Length 40-60 chars: +20 (30-39 or 61-70: +10). Keyword at
the start: +20 (starts within 25 chars: +12, later: +5, missing: +0).
Contains a number: +8. Curiosity marker (why/how/never/stop/secret/
mistake/truth/nobody/actually/wrong or a question): +6 each, max +12.
ALL-CAPS word: -10. Cap at 100, floor at 0. Show the reasons per title.

## Hard rules

1. **Invent nothing.** No number in a generated title unless it was in
   the user's input (no fake "7 tips" if the video has no list). No
   promised views, income, or results.
2. **Thumbnail text is at most 4 words.** Count them.
3. **[ASSUMPTION] discipline.** Anything not supplied (keyword, audience)
   is labelled `[ASSUMPTION]`, never presented as fact.
4. Scores are transparent rules, not a prediction. Say so.

## Example session

Input (fictional sample, `sample_data/sample_input.txt`): topic "I
tested a budget desk setup for one week", draft "My Desk Setup Tour
2026", keyword "budget desk setup". Output (verified dry run, full text
in `sample_data/expected_output.md`): the draft scores **48/100** (23
chars, keyword missing); the best option, "Budget desk setup: What
Actually Happened" (41 chars), scores **86/100**. 10 titles, 3 hooks, 5
thumbnail options (longest 3 words); validator 0 errors.

## How it works

Transparent fixed-rule scoring, no model guesswork. The package includes
a deterministic Python 3 (standard library only) demo of the same rules
plus an independent validator that re-derives every score and fails on
invented numbers or thumbnail text over 4 words.

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/yt.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/yt.json
# titles=10 hooks=3 thumbnails=5 max_thumb_words=3 best_score=86 draft_score=48 / 0 errors
```

## Honest limits

A score measures title mechanics (length, keyword position, markers),
not whether the video is good or the topic is in demand. It does not
check search volume, competition, or your channel analytics, and it
cannot promise clicks. Sample data is fictional and labelled.

## License

MIT — see `LICENSE`.
