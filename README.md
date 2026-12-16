# Make it Human

A Claude skill that takes the AI tells out of writing, plus a small Python
script that finds them for you.

The rules come from Wikipedia's
[Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing),
the field guide Wikipedia editors use to catch chatbot text. Editors there have
been collecting real examples since 2023, sorted by model era, so the list
covers the newer habits too (the 2026 word list, the "should be treated as X
rather than Y" hedges, and the flat punctuation that showed up once models were
tuned off em dashes).

## Before and after

Before:

> Nestled in the heart of Portland, Bear Studios stands as a testament to
> creative storytelling. Founded in 2019, marking a pivotal moment in indie
> animation, the studio boasts a vibrant team of artists, highlighting its
> commitment to craft. Despite its success, the studio faces several
> challenges. Despite these challenges, it continues to thrive.

The scanner flags 18 phrases in those four sentences.

After:

> Bear Studios is a three-person animation shop in Portland. It started in 2019.
> Its first short, about a bear who can't find his car keys, got 400,000 views
> in a month and paid for the studio's second computer. Money is still tight:
> they rent one room above a bike shop.

Zero hits. Notice that the fix wasn't swapping words. The rewrite adds facts the
first version never had. That's the main idea behind the skill. AI text trades
specific details for generic importance, so the cure is to put the details back
and cut the importance.

## What's inside

```
make-it-human/
  SKILL.md                    the instructions Claude follows
  references/ai-patterns.md   the full pattern catalog, about 60 patterns
  scripts/scan_ai_patterns.py the checker (Python 3.8+, no dependencies)
  scripts/check_wikipedia_updates.py  spots changes to the Wikipedia source pages
  updates/state.json          the Wikipedia revisions the catalog matches
  .github/workflows/          the monthly check
  tests/                      unit tests
```

Every pattern has an ID so a scanner hit points straight to its fix:

| ID | Group | Examples |
| --- | --- | --- |
| C1 to C10 | Content | inflated significance, "-ing" analysis tails, weasel sources, the "despite these challenges" ending |
| L1 to L7 | Language | AI vocabulary by era, avoiding "is/has", "not X but Y", rule of three, synonym cycling |
| S1 to S9 | Style | Title Case headings, heavy bold, "**Label:** text" bullets, emoji, em dashes, stray Markdown |
| U1 to U7 | Chatbot leftovers | "Certainly!", source hedges, unfilled placeholders, "In conclusion" |
| R1 to R5 | Citations | invented sources, `utm_source=chatgpt.com`, `oaicite` artifacts |
| M1 to M10 | Summaries and replies | "improved clarity and flow", "while preserving the original meaning", customer-service voice |
| H1 to H5 | Human habits to keep | plain "is/has", plain verbs, the odd "very" or "perhaps" |
| N | Not real signs | perfect grammar, formal tone, a stray "however" |

## Install

As a Claude Code skill, clone it into your skills folder:

```
git clone https://github.com/DownRange-75/Make-it-Human ~/.claude/skills/make-it-human
```

On Windows the folder is `%USERPROFILE%\.claude\skills\make-it-human`.

Claude picks it up on its own when you ask it to write or rewrite prose, or to
"humanize" or "de-AI" something. You can also call it by name.

For Claude.ai, zip the folder and upload it under Settings, Capabilities,
Skills.

## Using the scanner by itself

The script works on any text file, with or without Claude:

```
python scripts/scan_ai_patterns.py draft.txt
cat draft.txt | python scripts/scan_ai_patterns.py -
python scripts/scan_ai_patterns.py draft.txt --json
python scripts/scan_ai_patterns.py draft.txt --quiet
```

Sample output (trimmed), run on the "before" text above:

```
line    1  [C1] puffed-up significance: "a testament to"
line    3  [L2] avoids is/are/has: "boasts a"
line    5  [C9] challenges / future-outlook formula: "Despite these challenges"

18 phrase hit(s) in 53 words: C1x3, C6x1, C9x4, L1x6, L2x2, U7x2
warning [L1] AI-vocabulary cluster: 6 words (113.2 per 1k).
```

It exits with 0 when the text is clean and 1 when anything is flagged, so you
can use it in a pre-commit hook or CI job.

The scanner matches wording. It can't tell whether a sentence says anything, so
read the text as well. It will also flag a word you meant to use. One
"crucial" is fine; Wikipedia's point is that these words show up in clusters.

## Limits

This won't fool an AI detector and isn't meant to. The goal is writing people
want to read. Wikipedia itself says no single sign proves anything, and that
human readers are bad at spotting AI text by feel. Some of the patterns are
also ordinary human habits (lots of people love em dashes). Treat a hit as a
prompt to look again, not a verdict.

The patterns will go stale. The words models overuse change with each
generation, and the Wikipedia page changes with them.

## Staying current

A GitHub Action runs on the 1st of every month. It asks Wikipedia's API for the
latest revision of the three source pages and compares them with
`updates/state.json`. If anything changed, it opens an issue with the added and
removed lines and a link to each diff. It never edits the catalog itself; a
person reads the changes and updates the patterns. The check is free and needs
no API keys.

You can run the same check by hand:

```
python scripts/check_wikipedia_updates.py           # exit 10 means something changed
python scripts/check_wikipedia_updates.py --record  # after updating, save the new baseline
```

Issues and pull requests with newer examples are welcome.

## Running the tests

```
python -m unittest discover tests
```

## License and credit

The script and tests are MIT. The written guidance (`SKILL.md`, the pattern
catalog and this README) is adapted from Wikipedia and shared under
CC BY-SA 4.0, like the source. Details are in [NOTICE.md](NOTICE.md).

Not affiliated with Wikipedia or the Wikimedia Foundation. Credit for the
underlying research goes to the editors of WikiProject AI Cleanup.
