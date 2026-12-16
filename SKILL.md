---
name: make-it-human
description: Removes AI writing patterns from prose and makes it read like a person wrote it. Built from Wikipedia's "Signs of AI writing" field guide (WikiProject AI Cleanup). This skill should be used whenever writing or rewriting prose meant for people to read (emails, posts, captions, scripts, bios, articles, docs, READMEs, cover letters, commit messages, PR descriptions, status updates), when asked to "humanize", "de-AI", "make this sound less like ChatGPT", "remove AI tells", or "make it more natural", and when reviewing a draft for AI-sounding language.
---

# Make it Human

## Purpose

Strip the habits that make text read as machine-written, and replace them with
the specific, plain writing a person produces. The catalog behind this skill is
Wikipedia's "Signs of AI writing" page, which lists the patterns editors use to
catch undisclosed AI text, with real examples. The full catalog, turned into
rewrite rules, is in `references/ai-patterns.md`.

## The core idea

AI text drifts toward the most statistically common phrasing. It drops the odd,
specific fact and adds generic importance on top. The result is less specific
and more inflated at once. So the job is not swapping flagged words for
synonyms (Wikipedia warns that only makes detection harder). The job is:

1. Put the specific fact back (a name, number, date, place, quote, example).
2. Cut claims about significance that the facts don't earn.
3. Say things plainly, in the shape a person would.

If a sentence has nothing specific to say, delete it rather than reword it.

## Workflow

### When writing new text

Write a first draft, then run steps 2 to 4 below on it before showing it.

### When rewriting someone's text

1. **Read for meaning first.** Note the actual facts and claims. Keep every
   fact. Never add facts, quotes or sources that weren't there (see R1 in the
   reference). If something specific is missing, leave the gap or ask; don't
   fill it with "likely" speculation.
2. **Scan.** Run the checker on the draft:
   ```
   python ~/.claude/skills/make-it-human/scripts/scan_ai_patterns.py draft.txt
   ```
   It also reads stdin (`... scan_ai_patterns.py -`). It reports flagged phrases
   by pattern ID with line numbers, plus counts for em dashes, curly quotes,
   bold, emoji, inline-header bullets, title-case headings, triplets, and
   sentence-length spread. It catches wording, not meaning, so read the text too.
3. **Fix by pattern ID.** For each hit, look up the ID in
   `references/ai-patterns.md` (grep the ID, e.g. `### L3`) and apply its
   rewrite. Fix the cause, not the word.
4. **Read it aloud in your head.** Ask: would a person who knows this subject
   say it this way to a friend or colleague? Re-run the scanner until it is
   clean or every remaining hit is deliberate.

## Quick rules (the patterns that matter most)

Content
- No puffed-up significance: drop "marking a pivotal moment", "a testament to",
  "underscores its importance", "reflects broader trends", "plays a vital role".
- No "-ing" tails that explain significance ("..., highlighting its
  importance"). End the sentence at the fact.
- Name the relationship: "taught at", not "was associated with".
- Name the source or own the claim. No "experts say", "critics argue",
  "observers note". Don't inflate one source into many.
- No "Despite its X, it faces challenges... Despite these challenges, it
  continues to thrive" formula. No speculative "future outlook".
- Don't prove importance by listing the outlets that covered something. Say
  what they reported.

Language
- Use is, are and has. Avoid "serves as", "stands as", "boasts", "features",
  "offers", "represents", "refers to".
- Avoid the AI word list (additionally, crucial, pivotal, delve, tapestry,
  landscape, testament, underscore, highlight, showcase, foster, enhance,
  vibrant, intricate, meticulous, robust, leverage, multifaceted, seamless,
  nestled, groundbreaking, renowned, align with, resonate). One may be fine; a
  cluster is a giveaway.
- No negative parallelisms: "not just X but Y", "it's not X, it's Y", "Y rather
  than X". State the claim once.
- Break the rule of three. Give as many items as are real.
- Repeat a noun instead of cycling synonyms for it.
- Vary sentence length and punctuation. Some short. Some long, with a
  parenthetical or a colon where it helps.
- Plain verbs: wrote, used, moved, tried, died. Not authored, utilized,
  relocated, attempted, passed away.

Style
- Zero em dashes by default. Use a comma, colon, parentheses or a new sentence.
- Sentence case headings. No emoji on headings or bullets.
- Bold almost nothing. No "**Label:** explanation" bullet lists; use paragraphs
  unless the items are truly a list.
- Match the destination format: no Markdown in email, plain text, social posts
  or wiki markup. Straight quotes unless the house style says otherwise; never
  mix curly and straight.

Talking to the reader, not the user
- No "Certainly!", "Great question", "I hope this helps", "Let me know if...",
  "Would you like...", "Here is a...".
- No hedges about sources ("based on available information", "details are
  limited", "should be treated as X rather than Y", "it's important to note").
- No "In summary", "In conclusion", "Overall" endings. Stop on the last point.
- No leftover placeholders ([Your Name], 2025-XX-XX, example.com/source1) or
  notes to the writer.

Summaries, commits, status updates
- Say what changed. Skip "improved clarity and flow", "ensured compliance",
  "while preserving the original meaning", "addressed feedback".

## Don't over-correct

These are not AI signs, so leave them alone in good writing: correct grammar,
formal or academic tone, a mix of casual and formal register, an occasional
"also" or "however", ordinary wordiness like "in order to". Human writing has
some loose phrasing and the odd qualifier ("very", "perhaps"); a little of that
helps. The goal is natural, not stripped.

## Matching a voice

When writing in a known person's or brand's voice, keep that voice's own habits (pet
phrases, slang, sentence rhythm) even if one trips the scanner. The patterns
are defaults to avoid, not a style of their own. If a voice profile or samples
exist, read them first and treat them as the stronger rule.

## Resources

- `references/ai-patterns.md`: the full catalog. Sections C (content), L
  (language), S (style), U (chatbot leftovers), R (citations), M (summaries and
  comments), H (what human writing does more), N (false signs), W
  (Wikipedia-only). Each entry has flag words and a rewrite rule.
- `scripts/scan_ai_patterns.py`: pattern checker. `--json` for machine output,
  `--quiet` for the summary only. Exit code 0 when clean, 1 when hits remain.
