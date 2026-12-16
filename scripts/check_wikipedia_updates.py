#!/usr/bin/env python3
"""Check whether the Wikipedia pages behind Make it Human have changed.

Usage:
    python check_wikipedia_updates.py            # check, write a change report if needed
    python check_wikipedia_updates.py --record   # save the current revisions as the baseline
    python check_wikipedia_updates.py --json     # machine-readable result

Exit codes: 0 no change, 10 pages changed (report written), 2 error.

The baseline lives in updates/state.json. A check never moves the baseline.
Run --record only after the catalog has been updated to match the new
revisions, so a skipped or rejected update is reported again next time.
Uses only the Python standard library.
"""
import datetime
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request

PAGES = [
    "Wikipedia:Signs of AI writing",
    "Wikipedia:Signs of AI writing/Style",
    "Wikipedia:Signs of AI writing/Markup",
]
API = "https://en.wikipedia.org/w/api.php"
USER_AGENT = "Make-it-Human-update-check/1.0 (https://github.com/DownRange-75/Make-it-Human)"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "updates", "state.json")
PENDING = os.path.join(ROOT, "updates", "pending")


def api(params):
    params = dict(params, format="json", formatversion="2")
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def current_revisions():
    data = api({"action": "query", "prop": "revisions", "titles": "|".join(PAGES),
                "rvprop": "ids|timestamp"})
    out = {}
    for page in data["query"]["pages"]:
        if page.get("missing"):
            out[page["title"]] = None
            continue
        rev = page["revisions"][0]
        out[page["title"]] = {"revid": rev["revid"], "timestamp": rev["timestamp"]}
    return out


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def diff_lines(fromrev, torev):
    """Return (added, removed) text lines between two revisions."""
    data = api({"action": "compare", "fromrev": fromrev, "torev": torev, "prop": "diff"})
    body = data.get("compare", {}).get("body", "")
    added, removed = [], []
    for row in re.findall(r"<tr>(.*?)</tr>", body, re.S):
        for cls, cell in re.findall(r'<td class="(diff-addedline|diff-deletedline)[^"]*"[^>]*>(.*?)</td>', row, re.S):
            text = strip_tags(cell)
            if not text:
                continue
            (added if cls == "diff-addedline" else removed).append(text)
    return added, removed


def load_state():
    if not os.path.exists(STATE):
        return None
    with open(STATE, encoding="utf-8") as f:
        return json.load(f)


def save_state(revs):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    state = {"recorded": datetime.date.today().isoformat(), "pages": revs}
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
        f.write("\n")


def write_report(changes):
    os.makedirs(PENDING, exist_ok=True)
    today = datetime.date.today().isoformat()
    path = os.path.join(PENDING, f"{today}.md")
    lines = [f"# Wikipedia changes found {today}", "",
             "Review these and update references/ai-patterns.md, SKILL.md and the scanner",
             "where a change adds, removes or reworks a pattern. Then run",
             "`python scripts/check_wikipedia_updates.py --record`.", ""]
    for c in changes:
        lines += [f"## {c['title']}", "",
                  f"Revision {c['from']} -> {c['to']} (latest edit {c['timestamp']})",
                  f"Diff: https://en.wikipedia.org/w/index.php?diff={c['to']}&oldid={c['from']}", ""]
        if c.get("error"):
            lines += [f"Could not fetch the diff: {c['error']}", ""]
            continue
        lines += [f"### Added ({len(c['added'])} lines)", ""]
        lines += [f"+ {t}" for t in c["added"]] or ["(none)"]
        lines += ["", f"### Removed ({len(c['removed'])} lines)", ""]
        lines += [f"- {t}" for t in c["removed"]] or ["(none)"]
        lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path


def main(argv):
    as_json = "--json" in argv
    try:
        revs = current_revisions()
    except Exception as e:  # network, API or parse failure
        print(f"error: could not reach Wikipedia: {e}", file=sys.stderr)
        return 2

    if "--record" in argv:
        save_state(revs)
        print(f"Baseline saved to {os.path.relpath(STATE, ROOT)}")
        return 0

    state = load_state()
    if state is None:
        print("error: no baseline yet. Run with --record first.", file=sys.stderr)
        return 2

    changes = []
    for title, now in revs.items():
        before = state["pages"].get(title)
        if not now or not before or now["revid"] == before["revid"]:
            continue
        change = {"title": title, "from": before["revid"], "to": now["revid"], "timestamp": now["timestamp"]}
        try:
            change["added"], change["removed"] = diff_lines(before["revid"], now["revid"])
        except Exception as e:
            change["error"] = str(e)
        changes.append(change)

    report = write_report(changes) if changes else None
    if as_json:
        print(json.dumps({"changed": bool(changes), "report": report, "changes": changes}, indent=2, ensure_ascii=False))
    elif changes:
        for c in changes:
            extra = "" if c.get("error") else f": +{len(c['added'])} / -{len(c['removed'])} lines"
            print(f"CHANGED {c['title']} ({c['from']} -> {c['to']}){extra}")
        print(f"Report: {os.path.relpath(report, ROOT)}")
    else:
        print(f"No changes since baseline of {state['recorded']}.")
    return 10 if changes else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
