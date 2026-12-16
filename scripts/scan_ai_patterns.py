#!/usr/bin/env python3
"""Scan text for AI writing patterns from Wikipedia's "Signs of AI writing".

Usage:
    python scan_ai_patterns.py FILE [--json] [--quiet]
    python scan_ai_patterns.py -            # read stdin

Pattern IDs match references/ai-patterns.md. Exit code 0 when no phrase hits
and no style warnings, 1 otherwise.
"""
import json
import re
import statistics
import sys

# (id, label, regex). Regexes are case-insensitive and matched per line.
PHRASES = [
    # C1 puffed-up significance
    ("C1", "puffed-up significance",
     r"\b(stands as|serves as a (?:testament|reminder|symbol)|is a testament|a testament to|is a reminder"
     r"|(?:crucial|pivotal|vital|significant|key) (?:role|moment|turning point)"
     r"|underscor\w* (?:its|the|their) (?:importance|significance)"
     r"|highlight\w* (?:its|the|their) (?:importance|significance)"
     r"|reflects? (?:the )?broader|symboliz\w* (?:its|the) (?:ongoing|enduring|lasting)"
     r"|setting the stage for|marks? a (?:shift|turning point)|represents? a (?:significant )?shift"
     r"|evolving landscape|focal point|indelible mark|deeply rooted|forms? part of the (?:wider|broader)"
     r"|enduring legacy|lasting (?:impact|legacy|influence)|(?:this|the) distinction (?:matters|is important))\b"),
    ("C2", "\"shaped discussions about\"",
     r"\b(shaped (?:conversations|discussions|debates?) (?:about|around|on)|prompted (?:broader|wider) (?:reflection|discussions?)"
     r"|(?:wider|broader) (?:discussions?|debates?) (?:about|on|around))\b"),
    ("C3", "notability / media-coverage padding",
     r"\b(independent coverage|(?:local|regional|national|international|major) (?:media|news) (?:outlets|coverage|networks)"
     r"|(?:music|business|tech|trade) (?:outlets|publications)|has been (?:featured|profiled|cited) in"
     r"|extensively documented|prominent media outlets)\b"),
    ("C4", "\"source identifies X as\"",
     r"\b((?:records?|databases?|listings?|filings?|materials?|biography|profile|article|website) (?:identif\w+|lists?|records?|describes?) (?:him|her|them|it|the)"
     r"|was identified (?:by .{1,40} )?as|professional profile lists)\b"),
    ("C5", "\"active online presence\"",
     r"\b(maintains? an? (?:active|strong|robust) (?:digital|online|social media) presence|social media presence|digital presence)\b"),
    ("C6", "-ing significance tail",
     r",\s*(highlighting|underscoring|emphasizing|emphasising|reflecting|symbolizing|contributing to|fostering|cultivating|ensuring|showcasing|enhancing|encompassing|demonstrating|illustrating)\b"),
    ("C6", "superficial-analysis phrase",
     r"\b(valuable insights?|resonates? (?:deeply )?with|aligns? (?:closely )?with)\b"),
    ("C7", "vague connection",
     r"\b(in connection with|connected (?:with|to)|in association with|(?:closely |widely |particularly )?associated with)\b"),
    ("C8", "weasel attribution",
     r"\b(industry reports|observers (?:have )?(?:cited|noted|say)|experts (?:argue|say|believe|note)|(?:some )?critics (?:argue|say|note)"
     r"|several (?:sources|publications)|scholars (?:say|argue|note)|researchers (?:say|note)|is of interest to researchers"
     r"|widely (?:interpreted|regarded|considered|seen) as|many believe|it is (?:widely )?believed)\b"),
    ("C9", "challenges / future-outlook formula",
     r"\b(despite (?:its|their|these|this|the) [\w\s,-]{0,40}?(?:challenges|success|prosperity)|faces? (?:several|numerous|many|new) challenges"
     r"|despite these challenges|future (?:outlook|prospects|directions)|continues? to (?:evolve|thrive|flourish)"
     r"|the future of [\w\s]{1,40} lies in)\b"),
    ("C10", "\"X and Y\" praise heading",
     r"^\s*(?:#+\s*|=+\s*)?(awards and recognition|challenges and (?:legacy|future\w*)|legacy and impact|recognition)\s*=*\s*$"),
    # L1 AI vocabulary
    ("L1", "AI vocabulary",
     r"\b(additionally|boasts?|bolstered|crucial|delve[sd]?|delving|deep dive|emphasiz\w+|enduring|enhanc\w+|foster\w*|garner\w*"
     r"|highlight(?:s|ed|ing)?|interplay|intricat\w+|landscape|meticulous\w*|pivotal|robust|showcas\w+|tapestry|testament"
     r"|underscor\w+|valuable|vibrant|leverag\w+|multifaceted|seamless\w*|nestled|groundbreaking|renowned|realm"
     r"|navigat(?:e|ing) the|ever-evolving|game-chang\w+|paramount|holistic|synergy|empower\w*|unwavering|elevate[sd]?)\b"),
    # L2 copula avoidance
    ("L2", "avoids is/are/has",
     r"\b(serves as an?|serve as an?|stands as an?|functions as an?|operates as an?|holds the distinction of"
     r"|refers to the|ventured into|boasts an?|features an?|offers an?)\b"),
    # L3 negative parallelisms
    ("L3", "negative parallelism",
     r"(\bnot (?:only|just|merely|simply)\b.{0,80}\bbut\b|\bit'?s not (?:just |only )?[^.;]{1,60}[,;:\-—]\s*it'?s\b"
     r"|\bdoesn'?t just\b|\bisn'?t just\b|\bnot [^.,;]{1,40}, but\b|\brather than\b|\bno [^.,]{1,25}, no [^.,]{1,25}, just\b)"),
    # L4 definitional lead
    ("L4", "\"X refers to\" lead",
     r"^\s*[\w\"'“”() -]{3,60} refers to\b"),
    # U1 chatbot leftovers
    ("U1", "chatbot correspondence",
     r"\b(i hope this helps|of course!|certainly!|absolutely!|great question|you'?re absolutely right|would you like (?:me )?to"
     r"|is there anything else|let me know if|feel free to|here(?:'s| is) (?:a|an|the) (?:revised|detailed|quick|polished|breakdown)"
     r"|more detailed breakdown|happy to help|i'?d be happy to)\b"),
    # U2 hedging disclaimers
    ("U2", "source / reading hedge",
     r"\b(based on (?:the )?available information|(?:specific )?(?:details|information) (?:is|are) (?:limited|scarce)"
     r"|not (?:widely|extensively|publicly) (?:available|documented|disclosed|known)|in the (?:provided|available) (?:sources|search results|text)"
     r"|should be (?:treated|understood|read|viewed|presented) as|does not (?:by itself )?establish|should not be confused with"
     r"|should be distinguished from|it'?s (?:important|worth|crucial) (?:to note|noting|to remember)|it is (?:important|worth|crucial) (?:to note|noting|to remember)"
     r"|maintains a low profile|keeps (?:his|her|their) personal (?:life|details) private|as of my (?:last )?(?:knowledge|training) (?:update|cutoff))\b"),
    # U3 placeholders
    ("U3", "unfilled placeholder",
     r"(\[(?:your|insert|add|describe|article title|name|date|link|company|brief)[^\]]{0,60}\]|\b20\d\d-(?:xx|XX)-(?:xx|XX)\b"
     r"|INSERT_[A-Z_]+|PASTE_[A-Z_]+|example\.com/\w+|\(add your [^)]*\))"),
    # U4 writer notes
    ("U4", "note to the writer",
     r"\b(before (?:publishing|publication|submitting|submission)|editor'?s? note|drafting note|submission note|once confirmed|source audit"
     r"|delete this section|verify (?:this|before))\b|<!--"),
    # U5 refusals
    ("U5", "AI self-reference",
     r"\b(as an ai(?: language model)?|as a large language model|i cannot (?:provide|offer) .{0,30}, but i can)\b"),
    # U6 summaries
    ("U6", "section summary",
     r"(^|\.\s+)(in summary|in conclusion|overall|to sum up|in essence|ultimately),"),
    # U7 promotional tone
    ("U7", "brochure tone",
     r"\b(rich (?:cultural )?(?:heritage|history|tapestry)|natural beauty|in the heart of|diverse (?:array|range)|commitment to"
     r"|exemplif\w+|profound|breathtaking|stunning|must-visit|thoughtfully|captivat\w+)\b"),
    # R3 / R4 citation artifacts
    ("R3", "tracking parameter", r"(utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com)"),
    ("R4", "chatbot citation artifact", r"(contentReference\[oaicite:\d+\]|oaicite|↩)"),
    # M1-M5 summary / commit-message habits
    ("M1", "canned compliance / polish claim",
     r"\b(improved (?:clarity|readability|flow)|for (?:better )?clarity and (?:flow|readability)|ensured? (?:that )?.{0,40}(?:adheres?|complies)"
     r"|in compliance with|refined (?:the )?tone|encyclopedic (?:tone|style)|streamlined)\b"),
    ("M2", "\"while preserving\" procedural note",
     r"\b(while (?:preserving|retaining|maintaining) (?:the )?(?:original|existing)|preserved (?:the )?(?:original|existing)|retained (?:the )?(?:original|existing))\b"),
    ("M5", "states the obvious",
     r"\b(address(?:ed|ing) (?:the )?reviewer(?:'s)? feedback|per reviewer feedback)\b"),
    ("M6", "customer-service voice",
     r"\b(i have carefully reviewed|apologi[sz]e for any inconvenience|i'?m (?:fully )?committed to|let'?s work together"
     r"|please (?:point them out|let me know) and i will)\b"),
]

# Plain-verb substitutions (H2)
STIFF = r"\b(authored|relocated|utiliz\w+|attempted|passed away|commenced|endeavou?r\w*|facilitat\w+|in order to)\b"

EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅]")
TRIPLET_RE = re.compile(r"\b\w+(?: \w+){0,3}, \w+(?: \w+){0,3},? (?:and|or) \w+(?: \w+){0,3}\b")
INLINE_HEADER_RE = re.compile(r"^\s*(?:[-*•–#]|\d+\.)\s+(?:\*\*[^*]{1,60}:\*\*|\*\*[^*]{1,60}\*\*:|[A-Z][\w &/'-]{1,40}:)\s")
HEADING_RE = re.compile(r"^\s*(#{1,6}\s+|=+\s*)(.+?)\s*=*\s*$")
SMALL = {"a", "an", "the", "and", "or", "of", "in", "on", "for", "to", "with", "at", "by", "vs", "from"}


def is_title_case(text):
    words = [w for w in re.findall(r"[A-Za-z][\w'-]*", text)]
    big = [w for w in words if w.lower() not in SMALL]
    if len(big) < 3:
        return False
    return all(w[0].isupper() for w in big[1:])


def sentences(text):
    clean = re.sub(r"[#*_`>]", " ", text)
    parts = re.split(r"(?<=[.!?])\s+", clean)
    return [p for p in parts if len(p.split()) >= 2]


def blank_code_blocks(text):
    """Replace fenced code blocks with spaces, keeping newlines so offsets and line numbers hold."""
    out, in_code = [], False
    for line in text.split("\n"):
        fence = line.strip().startswith("```")
        if fence or in_code:
            out.append(" " * len(line))
        else:
            out.append(line)
        if fence:
            in_code = not in_code
    return "\n".join(out)


def join_wrapped(text):
    """Turn single line breaks inside a paragraph into spaces (same length), so
    phrases that wrap across lines still match. Blank lines, list items and
    headings keep their breaks."""
    chars = list(text)
    for i, ch in enumerate(chars):
        if ch != "\n":
            continue
        nxt = text[i + 1:i + 4]
        prev_blank = i == 0 or text[i - 1] == "\n"
        if prev_blank or nxt[:1] in ("\n", "") or re.match(r"\s*(?:[-*#>|=•–]|\d+\.)", nxt):
            continue
        chars[i] = " "
    return "".join(chars)


def scan(text):
    text = text.replace("\r\n", "\n")
    lines = text.split("\n")
    body = blank_code_blocks(text)
    joined = join_wrapped(body)
    hits = []
    stiff = re.compile(STIFF, re.IGNORECASE)

    def line_of(pos):
        return body.count("\n", 0, pos) + 1

    for pid, label, rx in PHRASES:
        pattern = re.compile(rx, re.IGNORECASE | re.MULTILINE)
        anchored = rx.startswith("^") or "(^|" in rx
        source = body if anchored else joined
        for m in pattern.finditer(source):
            hits.append({"id": pid, "label": label, "line": line_of(m.start()),
                         "match": re.sub(r"\s+", " ", m.group(0)).strip()})
    for m in stiff.finditer(joined):
        hits.append({"id": "H2", "label": "stiff verb (use plain word)", "line": line_of(m.start()),
                     "match": re.sub(r"\s+", " ", m.group(0))})

    words = len(re.findall(r"\b\w+\b", text))
    sents = sentences(text)
    lengths = [len(s.split()) for s in sents]
    is_are = len(re.findall(r"\b(is|are|was|were|has|have)\b", text, re.I))
    stats = {
        "words": words,
        "sentences": len(sents),
        "em_dashes": text.count("—"),
        "spaced_hyphen_dashes": len(re.findall(r"\w - \w", text)),
        "curly_quotes": len(re.findall("[“”‘’]", text)),
        "straight_quotes": len(re.findall("[\"']", text)),
        "bold_spans": len(re.findall(r"\*\*[^*]+\*\*", text)),
        "emoji": len(EMOJI_RE.findall(text)),
        "inline_header_bullets": sum(1 for l in lines if INLINE_HEADER_RE.match(l)),
        "title_case_headings": sum(1 for l in lines if (m := HEADING_RE.match(l)) and is_title_case(m.group(2))),
        "triplets": len(TRIPLET_RE.findall(text)),
        "avg_sentence_len": round(statistics.mean(lengths), 1) if lengths else 0,
        "sentence_len_stdev": round(statistics.pstdev(lengths), 1) if len(lengths) > 1 else 0,
        "copula_per_100_words": round(100 * is_are / words, 2) if words else 0,
    }

    warnings = []
    per1k = 1000 / max(words, 1)
    if stats["em_dashes"]:
        warnings.append(("S8", f"{stats['em_dashes']} em dash(es). Default is zero."))
    if stats["curly_quotes"] and stats["straight_quotes"]:
        warnings.append(("S7", "Mixed curly and straight quotes."))
    if stats["bold_spans"] > max(2, words / 300):
        warnings.append(("S2", f"{stats['bold_spans']} bold spans. Bold almost nothing."))
    if stats["emoji"]:
        warnings.append(("S5", f"{stats['emoji']} emoji."))
    if stats["inline_header_bullets"] >= 2:
        warnings.append(("S3", f"{stats['inline_header_bullets']} 'Label: text' bullets. Prefer prose."))
    if stats["title_case_headings"]:
        warnings.append(("S1", f"{stats['title_case_headings']} Title Case heading(s). Use sentence case."))
    if stats["triplets"] * per1k > 6 and stats["triplets"] >= 3:
        warnings.append(("L5", f"{stats['triplets']} X, Y and Z triplets. Break the rule of three."))
    if len(lengths) >= 6 and stats["sentence_len_stdev"] < 5:
        warnings.append(("L7", f"Sentence lengths too uniform (stdev {stats['sentence_len_stdev']}). Vary them."))
    if words >= 150 and stats["copula_per_100_words"] < 1.5:
        warnings.append(("L2", f"Few is/are/has ({stats['copula_per_100_words']} per 100 words)."))
    l1 = sum(1 for h in hits if h["id"] == "L1")
    if l1 * per1k > 8 and l1 >= 3:
        warnings.append(("L1", f"AI-vocabulary cluster: {l1} words ({round(l1 * per1k, 1)} per 1k)."))
    return hits, stats, warnings


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    flags = {a for a in argv if a.startswith("--")}
    if not args:
        print(__doc__)
        return 2
    src = args[0]
    if src == "-":
        text = sys.stdin.read()
    else:
        with open(src, encoding="utf-8", errors="replace") as f:
            text = f.read()
    hits, stats, warnings = scan(text)

    if "--json" in flags:
        print(json.dumps({"hits": hits, "stats": stats,
                          "warnings": [{"id": i, "message": m} for i, m in warnings]}, indent=2, ensure_ascii=False))
    else:
        if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
            try:
                sys.stdout.reconfigure(encoding="utf-8")
            except AttributeError:
                pass
        if "--quiet" not in flags:
            for h in sorted(hits, key=lambda h: (h["line"], h["id"])):
                print(f"line {h['line']:>4}  [{h['id']}] {h['label']}: \"{h['match']}\"")
            if hits:
                print()
        by_id = {}
        for h in hits:
            by_id[h["id"]] = by_id.get(h["id"], 0) + 1
        print(f"{len(hits)} phrase hit(s) in {stats['words']} words"
              + (": " + ", ".join(f"{k}x{v}" for k, v in sorted(by_id.items())) if by_id else ""))
        for pid, msg in warnings:
            print(f"warning [{pid}] {msg}")
        print(f"sentences {stats['sentences']}, avg {stats['avg_sentence_len']} words, "
              f"stdev {stats['sentence_len_stdev']}; is/are/has {stats['copula_per_100_words']}/100w")
        if not hits and not warnings:
            print("Clean. Still read it once for meaning and specifics.")
    return 0 if not hits and not warnings else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
