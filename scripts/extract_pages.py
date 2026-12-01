#!/usr/bin/env python3
"""Extract the text of every page of a datasheet PDF into a JSON file (step 1 of SKILL.md).

Text is NFKC-normalized (so ligatures like "ﬃ" become "ffi") and whitespace is collapsed,
which makes the quotes in facts.json easy to verify with a plain substring match.

Usage:
    python3 scripts/extract_pages.py input/AR60-datasheet.pdf --out work/pages.json
"""
import argparse
import json
import re
import unicodedata

from pypdf import PdfReader


def normalize(text):
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("−", "-")  # typographic minus -> hyphen-minus
    return re.sub(r"\s+", " ", text).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--out", default="work/pages.json")
    args = ap.parse_args()
    reader = PdfReader(args.pdf)
    pages = [{"page": i + 1, "text": normalize(p.extract_text() or "")} for i, p in enumerate(reader.pages)]
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"source": args.pdf, "pages": pages}, f, ensure_ascii=False, indent=2)
    print(f"{len(pages)} pages -> {args.out}")


if __name__ == "__main__":
    main()
