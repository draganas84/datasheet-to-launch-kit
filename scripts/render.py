#!/usr/bin/env python3
"""Turn checked drafts into publishable files with page citations (step 8 of SKILL.md).

Fact markers like [F07] become page references to the datasheet:
  - Markdown: "[p. 1]" inline, plus a sources list at the end.
  - HTML: a superscript "p. 1" link to a sources section added before </body>. Files named
    *one-pager* get a one-line source note instead, so they stay on one printed page.
  - Files named *posts*: markers are removed from the post text (social posts don't carry footnotes),
    and a sources list per post is kept below a divider for the reviewer.

Usage:
    python3 scripts/render.py output/drafts --out output/final [--facts work/facts.json]
"""
import argparse
import html
import json
import re
from pathlib import Path

MARKER_RE = re.compile(r"\s*\[(F\d{2}(?:\s*,\s*F\d{2})*)\]")


def ids(m):
    return [x.strip() for x in m.group(1).split(",")]


def pages(fids, facts):
    ps = sorted({facts[f]["page"] for f in fids})
    return "p. " + ", ".join(map(str, ps))


def sources_md(used, facts, doc):
    lines = [f"\n---\n\nSources: {doc}\n"]
    for f in sorted(used):
        lines.append(f"- {f}, page {facts[f]['page']}: \"{facts[f]['quote']}\"")
    return "\n".join(lines) + "\n"


def render_md(text, facts, doc, posts):
    used = set()

    def sub(m):
        used.update(ids(m))
        return "" if posts else f" [{pages(ids(m), facts)}]"
    out = MARKER_RE.sub(sub, text)
    return out.rstrip() + "\n" + sources_md(used, facts, doc)


def render_html(text, facts, doc, compact=False):
    used = set()

    def sub(m):
        fs = ids(m)
        used.update(fs)
        title = html.escape(" | ".join(facts[f]["quote"] for f in fs), quote=True)
        return f'<sup class="cite"><a href="#src-{fs[0]}" title="{title}">{pages(fs, facts)}</a></sup>'
    out = MARKER_RE.sub(sub, text)
    items = "".join(f'<li id="src-{f}">{f}, page {facts[f]["page"]}: &ldquo;{html.escape(facts[f]["quote"])}&rdquo;</li>'
                    for f in sorted(used))
    if compact:  # one-page print documents: the superscripts carry the page numbers
        block = f'<p class="sources">Superscripts give the source page in {html.escape(doc)}.</p>'
        return out.replace("</body>", block + "\n</body>", 1)
    block = (f'<section class="sources"><div class="wrap"><p><b>Sources:</b> {html.escape(doc)}</p>'
             f'<ol>{items}</ol></div></section>')
    return out.replace("</body>", block + "\n</body>", 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("drafts")
    ap.add_argument("--out", default="output/final")
    ap.add_argument("--facts", default="work/facts.json")
    args = ap.parse_args()
    data = json.load(open(args.facts, encoding="utf-8"))
    facts = {f["id"]: f for f in data["facts"]}
    doc = data.get("document", data["source"])
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for p in sorted(Path(args.drafts).iterdir()):
        text = p.read_text(encoding="utf-8")
        if p.suffix in (".html", ".htm"):
            result = render_html(text, facts, doc, compact="one-pager" in p.stem)
        else:
            result = render_md(text, facts, doc, posts="posts" in p.stem)
        (out / p.name).write_text(result, encoding="utf-8")
        print(f"{p.name} -> {out / p.name}")


if __name__ == "__main__":
    main()
