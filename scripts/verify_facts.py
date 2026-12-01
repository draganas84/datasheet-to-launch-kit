#!/usr/bin/env python3
"""Check that every fact in facts.json is backed by its datasheet page (step 3 of SKILL.md).

For each fact:
  - the quote must appear verbatim on the cited page (after the same normalization as extract_pages.py),
  - every number in the fact's value must also appear in the quote, so a value can't drift from its source.

A quote found on a different page than cited is reported with the page it was actually found on.

Usage:
    python3 scripts/verify_facts.py --pages work/pages.json --facts work/facts.json
Exit code 1 if any fact fails.
"""
import argparse
import json
import re
import sys
import unicodedata

NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")


def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("−", "-")
    return re.sub(r"\s+", " ", s).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", default="work/pages.json")
    ap.add_argument("--facts", default="work/facts.json")
    args = ap.parse_args()
    pages = {p["page"]: norm(p["text"]) for p in json.load(open(args.pages, encoding="utf-8"))["pages"]}
    facts = json.load(open(args.facts, encoding="utf-8"))["facts"]

    failures, ids = [], set()
    for f in facts:
        if f["id"] in ids:
            failures.append((f["id"], "duplicate fact id"))
        ids.add(f["id"])
        quote = norm(f["quote"])
        page_text = pages.get(f["page"])
        if page_text is None:
            failures.append((f["id"], f"cited page {f['page']} does not exist"))
            continue
        if quote not in page_text:
            elsewhere = [n for n, t in pages.items() if quote in t]
            hint = f" (found on page {elsewhere[0]})" if elsewhere else " (not found on any page)"
            failures.append((f["id"], f"quote not on cited page {f['page']}{hint}"))
            continue
        missing = [n for n in NUM_RE.findall(norm(f.get("value", ""))) if n not in quote]
        if missing:
            failures.append((f["id"], f"value numbers {missing} not in quote"))

    for fid, msg in failures:
        print(f"FAIL {fid}: {msg}")
    print(f"{len(facts) - len({f for f, _ in failures})}/{len(facts)} facts verified against the datasheet")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
