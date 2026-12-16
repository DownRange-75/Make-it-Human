# AI writing patterns: full catalog

Source: Wikipedia, "Wikipedia:Signs of AI writing" and its "/Style" subpage
(WikiProject AI Cleanup), read 2026-12-16. Adapted under CC BY-SA 4.0; this
file is shared under the same license. See NOTICE.md. Wikipedia wrote it as a field guide
for spotting AI text in encyclopedia articles. This file turns each sign into
a rewrite rule for any kind of writing. Patterns that only apply to Wikipedia
markup are kept at the end, generalized where they still matter.

The page's central warning applies here too: these are signs of a deeper
problem, not the problem itself. LLMs regress to the mean. They swap the rare,
specific fact ("inventor of the first train-coupling device") for the common,
generic praise ("a revolutionary titan of industry"). The subject gets less
specific and more exaggerated at the same time. Swapping a flagged word for a
synonym leaves that problem in place. The fix is almost always: say the
specific thing, or cut the sentence.

Grep tip: every pattern below has an ID like `C1` or `L3`. Search this file
for the ID, or for a flagged word, to jump to it.

---

## C. Content patterns (what gets said)

### C1. Puffed-up significance, legacy and broader trends
Flag words: stands/serves as, is a testament/reminder, a crucial/pivotal/vital/
significant/key role/moment, underscores/highlights its importance/significance,
reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the,
setting the stage for, marking/shaping the, represents/marks a shift, key
turning point, evolving landscape, focal point, indelible mark, deeply rooted,
forms part of the wider, "[the] distinction matters because".
What it looks like: a plain fact followed by a claim about what it "represents"
in some bigger story. Happens even for etymology, population counts, or minor
details, sometimes after a hedge admitting the thing is minor.
Variants: biology text that over-ties a species to "the broader ecosystem" or
dwells on conservation status when nothing is known; mid-2026+ text that says a
fact's presence in a source "reflects the importance" of the subject.
Rewrite: state the fact and stop. If it truly mattered, show the consequence
with a concrete detail (a date, a number, a named effect).
- Before: "Founded in 1989, marking a pivotal moment in the evolution of regional statistics."
- After: "Founded in 1989. It was the first regional statistics office in Spain."

### C2. "It shaped discussions about..."
Flag words: has/have shaped conversations/discussions/debate about, prompted
broader reflection on, contributed to wider discussions about.
What it looks like: placing the subject inside vague "debates", often with a
list of three topics.
Rewrite: name who discussed it, where, and what they said. If you can't, cut it.

### C3. Over-attribution, notability and media coverage
Flag words: independent coverage, local/regional/national media outlets,
music/business/tech outlets, trade publications, cited/featured/profiled in,
"has been extensively documented across major national and regional media".
What it looks like: proving importance by listing the kinds of outlets that
covered something, instead of saying what they reported.
Rewrite: report the content. "Wired profiled her in 2024 for X" beats a list of
outlet names.

### C4. Over-stressing that a source "identifies" something
Flag words: databases/records/listings/filings identify/list/describe X as, was
identified by [source] as, is listed in, their professional profile lists, "the
article identified him as", "his biography records that".
What it looks like: every fact framed as "Source Y identifies X as Z", repeated
paragraph after paragraph, even for trivial or uncontested facts.
Rewrite: state the fact directly and cite once. "He was the union's lawyer."

### C5. "Maintains an active online presence"
Flag words: maintains an active/strong digital presence, social media presence,
actively shares updates.
Rewrite: delete, or give the useful fact (which platform, how many followers,
what they post) if the reader needs it.

### C6. Superficial analysis tacked on with "-ing" phrases
Flag words: highlighting/underscoring/emphasizing..., ensuring..., reflecting/
symbolizing..., contributing to..., cultivating/fostering..., encompassing...,
enhancing..., valuable insights, align/resonate with.
What it looks like: a fact, then a comma, then a present participle clause that
explains its "significance": "...6 platforms, contributing to the socio-economic
development of the region." Newer models pin these to named people who never
said them ("Roger Ebert highlighted its lasting influence").
Rewrite: end the sentence at the fact. Move real analysis into its own sentence
with its own evidence, or drop it.

### C7. Vague "connected to / associated with"
Flag words: in connection with, connected with/to, in association with,
associated with, particularly/widely associated.
What it looks like: "She was associated with science education at X" instead of
"She taught science at X."
Rewrite: name the actual relationship: worked for, founded, taught, wrote,
owned, sued, married.

### C8. Weasel attributions and overgeneralized opinion
Flag words: industry reports, observers have cited, experts argue, some critics
argue, several sources/publications (when one or two exist), scholars/researchers
say, "is of interest to researchers", "widely interpreted as", such as (in front
of a list that is actually complete).
Rewrite: name the source or own the claim. Don't turn one review into "critics".
Don't write "such as" before a full list.

### C9. Formula conclusions about challenges and future prospects
Flag words: Despite its..., faces several challenges, Despite these challenges,
Challenges and Legacy, Future Outlook, continues to evolve, "the future of X lies
in its ability to".
What it looks like: "Despite its [praise], X faces challenges including [list].
Despite these challenges, X continues to thrive / remains vital." Often the last
section of a rigid outline.
Rewrite: if a problem matters, describe it specifically where it belongs. Skip
the upbeat closing pivot. No speculative "future" paragraph without evidence.

### C10. "X and Y" headings, especially "Awards and recognition"
What it looks like: section titles built as pairs ("Challenges and Legacy",
"Sustainability and Future Challenges"), and a "Recognition" section that
exists to stack praise.
Rewrite: use plain, single-idea headings. Fold real awards into the narrative.

---

## L. Language and grammar patterns (how it gets said)

### L1. AI vocabulary density
Overused words by era (from the page):
- 2023 to mid-2024 (GPT-4): additionally, boasts, bolstered, crucial, delve,
  emphasizing, enduring, garner, intricate/intricacies, interplay, key,
  landscape, meticulously, pivotal, underscore, tapestry, testament, valuable,
  vibrant.
- Mid-2024 to mid-2025 (GPT-4o): align with, bolstered, crucial, emphasizing,
  enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore,
  vibrant.
- Mid-2025 to mid-2026 (GPT-5): emphasizing, enhance, highlighting, showcasing,
  plus the notability/coverage words in C3.
- Mid-2026 on (GPT-6): challenge, clearer, dependable, echoed, foster, leverage,
  matters, multifaceted, practical, prioritize, quietly, steady, universally.
  Comes with lots of periods and commas and short sentences held to about 8 to
  20 words.
- Grok: pseudo-scientific words (causal, empirical, correlate) and underscore.
- Also listed: deep dive, robust, showcase, "tapestry"/"landscape" as abstract
  nouns, "boasts" meaning "has", "highlight" and "underscore" as verbs.
The page says to read this literally: synonyms of these words are not flagged.
One or two is coincidence. A cluster is the strongest single tell.
Rewrite: use the plainest word that is true. "Has" for boasts, "show" or nothing
for showcase/highlight/underscore, "important" or a reason for crucial/pivotal,
"look at" for delve, cut "additionally" or use "also".

### L2. Avoiding plain "is", "are" and "has"
Flag words: serves as, stands as, marks, functions as, operates as, represents
[a], boasts/features/maintains/offers [a], refers to, holds the distinction of
being, began his career as, ventured into X as.
What it looks like: "The gallery serves as the exhibition space and features four
rooms" for "The gallery is the exhibition space. It has four rooms."
Rewrite: use is/are/has. Human text uses them far more.

### L3. Negative parallelisms
Three shapes:
- "Not just X, but also Y" / "not only... but..." / "It's not just X, it's Y" /
  "doesn't just X; it Y".
- "Not X, but Y" / "It's not X, it's Y" / "no X, no Y, just Z" / "This isn't A
  - it's B."
- "Y rather than X" (common in 2026 output): "a bridge rather than a replacement".
Also the cross-sentence version: "He came from a famous family. His life,
however, took a different path."
What it does: argues against a misconception nobody raised.
Rewrite: say the positive claim once. "The film adapts the legend for a modern
audience." Only use contrast when a reader really would assume the opposite.

### L4. Defining a topic as if it were a named thing
What it looks like: "List of songs about Mexico is a curated compilation...",
"Catchment area refers to...", "X under Y refers to the deliberate..."
Rewrite: start with the subject itself, not with a definition of its label.

### L5. Rule of three
What it looks like: adjective, adjective, adjective; or short phrase, short
phrase, and short phrase. Used to make thin analysis look thorough. Stronger
tell where nobody would bother with a flourish (summaries, notes, commit
messages).
Rewrite: list as many items as are real. Two is fine. Four is fine. One is often
best. Break up any run of triplets.

### L6. Elegant variation (historical but still seen)
What it looks like: refusing to repeat a noun, so "Soviet artistic constraints"
becomes "the confines of state-imposed artistic norms" becomes "the constraints
imposed by the Soviet regime". Caused by repetition penalties.
Rewrite: pick one term and repeat it. Readers track a repeated word easily.

### L7. Uniform punctuation and sentence shape (2026+)
What it looks like: newer models are tuned off em dashes and now barely use any
punctuation besides periods and commas. Sentences sit at a steady 8 to 20 words.
Rewrite: vary sentence length on purpose: a 4-word sentence, then a 30-word one.
Use parentheses, colons, semicolons and questions where they fit naturally.

---

## S. Style and formatting patterns

### S1. Title Case In Headings
Use sentence case: "Impact of technology", not "Impact of Technology".

### S2. Overused boldface
Bolding every name, award or "key takeaway". Bold almost nothing in prose. At
most one bold phrase per section, and only for a term being defined or a real
warning.

### S3. Inline-header vertical lists
Bullets shaped like "**Label:** sentence of explanation." over and over, or the
same with no colon. Replace with prose paragraphs when the items connect. Keep a
list only for truly parallel, scannable items, and then drop the bold labels.

### S4. Heading errors
A heading that repeats the document title at the top; skipped heading levels;
several top-level headings; a heading that only holds other headings with no
text under it. Use one title, nest properly, and put text under every heading.

### S5. Emoji as formatting
Emoji in front of headings or bullets (🚀 ✨ 📚 🌿). Remove them.

### S6. Tables for things that should be sentences
Small two- or three-row tables that read better as one sentence. Only use a
table for data a reader will scan across rows and columns.

### S7. Curly quotes and apostrophes (mixed or unexpected)
ChatGPT and DeepSeek use “ ” and ’; some mix curly and straight in one text.
Match the destination: straight quotes for plain text, code, wiki and email
unless the house style uses typographic quotes. Never mix.

### S8. Em dashes (historical 2022 to Sept 2026, still common)
Used far more than human writers in the same genre, often spaced " — ", for
punchy sales-style emphasis where a comma, colon or parentheses would do. A July
2026 study found Claude still uses more em dashes than professional writers.
Rewrite: default to zero em dashes. Use a comma, colon, parentheses or a new
sentence. Don't just swap " — " for " - ".

### S9. Markdown leaking into the wrong medium
Asterisks for bold, # headings, `---` dividers, [text](url) links, or triple
backtick blocks in a place that doesn't render Markdown (email, wiki, social
posts, Word docs, plain text). Match the destination's format.

---

## U. Talking to the user instead of the reader

### U1. Chatbot correspondence left in the text
Flag words: I hope this helps, Of course!, Certainly!, Absolutely!, You're
absolutely right!, Great question, Would you like..., Is there anything else,
let me know, feel free to, here is a..., a more detailed breakdown, "a
Wikipedia-style article".
Also: step-by-step coaching voice ("Let's walk through this cleanly. Step 1 —").
Rewrite: deliver the content only. No opener, no offer at the end.

### U2. Hedging disclaimers about sources and how to read them
Three eras:
- Mid-2026+: "[claim] should be treated as X rather than Y", "this does not by
  itself establish that...", "should not be confused with", "should be
  distinguished from".
- 2024 to 2025: "While specific details are limited/scarce...", "not widely
  available/documented/disclosed", "based on available information", "in the
  provided sources/search results", "maintains a low profile", "keeps personal
  details private", followed by speculation about what is "likely" true.
- 2023 to 2024: "It's important to note/remember that...", "It is crucial to
  differentiate...", safety advice to an imagined reader.
Rewrite: if information is missing, leave the gap or say plainly "I couldn't
find X." Never pad with what is "likely". Trust the reader to weigh a source.

### U3. Unfilled template placeholders
[Your Name], [Describe the section...], [Article Title 1], (Add your URL here),
2025-XX-XX dates, INSERT_SOURCE_URL_30, PASTE_YOUTUBE_URL_HERE, example.com/source1.
Rewrite: fill every placeholder or remove the line. Search the final text for
`[`, `XX`, `INSERT`, `PASTE`, `example.com` before delivering.

### U4. Instructions to the writer left in the text
"Delete this section before submission", "Editor note:", "Verify before
publishing", "once confirmed", "source audit", HTML comments with to-do notes.
Rewrite: remove all meta-notes from deliverable text.

### U5. Knowledge-cutoff statements and refusals (historical)
"As of my last knowledge update...", "As an AI language model...", "I'm sorry,
I can't..., but I can...". Never include these in written content.

### U6. Section summaries (historical but still seen)
"In summary,", "In conclusion,", "Overall,", a "Conclusion" heading, or a closing
line restating the paragraph. Rewrite: end on the last real point.

### U7. Promotional, travel-brochure tone (historical 2023 to 2025)
Flag words: boasts a, vibrant, rich, profound, enhancing, showcasing,
exemplifies, commitment to, natural beauty, nestled, in the heart of,
groundbreaking, renowned, featuring, diverse array, seamlessly, thoughtfully.
Rewrite: neutral, specific description. Replace adjectives with facts.

---

## R. Citations and sources (when writing with references)

- R1. Never invent a source, URL, DOI, ISBN, page number or quote. Hallucinated
  citations are one of the strongest signs. Broken links, invalid ISBN
  checksums, and DOIs that resolve to unrelated papers all give it away.
- R2. Book citations need page numbers that actually support the claim.
- R3. Strip tracking parameters from URLs: `utm_source=chatgpt.com`,
  `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`.
- R4. Don't expose chatbot citation artifacts: `contentReference[oaicite:1]`,
  `↩` back-links, footnotes defined but never used, references with no inline use.
- R5. Don't attach analysis to a named source that didn't say it.

---

## M. Meta, summary and comment patterns

These come from Wikipedia edit summaries and talk-page comments, but the same
habits show up in commit messages, changelogs, PR descriptions, status updates
and emails.

- M1. Canned compliance assurances: "ensured that... adheres to", "refined,
  enhanced, enriched, streamlined, improved", "for clarity and flow", "in
  compliance with [style guide]", "neutral/encyclopedic tone". Say what changed.
- M2. Procedural statements about what was NOT changed: "preserved the original
  meaning", "retained existing structure", "avoided...", "while preserving...".
  Humans rarely mention what they left alone.
- M3. Boasting about sourcing: "expanded with sourced information", "added
  verified details", "with independent reliable secondary sources (list)".
- M4. Itemizing parameter, template or field names in a summary for no reason.
- M5. Stating the obvious: "addressed reviewer feedback", "made edits for the
  article".
- M6. Customer-service voice in replies: "I have carefully reviewed",
  "apologize for any inconvenience I may have caused", "If there are specific
  issues, please point them out and I will resolve them", "I'm committed to",
  "Let's work together".
- M7. Long replies broken into headed sections with a "Conclusion".
- M8. Citing rules or shortcuts that don't exist, or misquoting real ones.
- M9. Reviewer notes or "submission statements" explaining why the work meets
  the standard.
- M10. Pre-filled boilerplate (templates, tags, status headers) that a human
  would never add up front.

---

## H. What human writing does more (add these back)

Wikipedia lists syntax that human-written articles use more often than AI text:
- H1. Simple is/has phrases: "there is a", "it has a".
- H2. Plain verbs over stiff synonyms: wrote (not authored), moved (not
  relocated), used (not utilized), tried (not attempted), died (not passed away).
- H3. Definite and superlative statements when true: "one of the best", "the
  only", "the first".
- H4. Qualifiers and intensifiers in moderation: very, perhaps, tends to.
- H5. Ordinary wordy constructions now and then: "as a result of", "in order
  to", "all of the", "a part of", "the fact that". Don't over-polish.

---

## N. Not reliable signs (don't over-correct)

The page warns these do not indicate AI, so don't strip them out of good prose:
perfect grammar; a mix of casual and formal register; formal or academic tone in
general; transition words in isolation (only "Additionally", "Consequently",
"Notably" at sentence start were overused); unsourced content; correct markup.
Non-native writers often avoid repetition on purpose, so elegant variation alone
proves nothing.

---

## W. Wikipedia-only signs (for completeness)

Kept so the catalog is complete. Mostly relevant only when writing wiki pages:
pre-placed `{{AfC submission|d}}` decline templates; unneeded maintenance
templates; nonexistent categories or templates; canned user pages ("About Me",
"My Interests", "Let's Connect!" with emoji); "Submission statements" for AfC
reviewers; outdated `access-date` values; abrupt cut-offs mid-sentence;
permissions gaming with mass AI edits; sudden shifts in an editor's style;
model-specific idiolects (ChatGPT and Grok lean on broad context, Gemini and
Claude are more concise); content biases from training data.
