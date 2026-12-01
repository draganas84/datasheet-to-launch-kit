#!/usr/bin/env python3
"""Check every claim in a launch-kit draft against the verified facts (step 6 of SKILL.md).

Drafts cite facts inline with markers like [F07] or [F06, F28]. For every sentence:

  CLAIM-01  hard fail  A sentence contains a number but cites no fact.
  CLAIM-02  hard fail  A number in the sentence doesn't appear in any fact the sentence cites.
  CLAIM-03  hard fail  A cited fact ID doesn't exist in facts.json.
  CLAIM-04  hard fail  A cited fact has a required qualifier (e.g. "internal tests") and the sentence drops it.
  CLAIM-05  hard fail  The sentence matches a forbidden pattern (e.g. calling a pending certification done).
  CLAIM-06  hard fail  Em dash.
  CLAIM-07  flag       Unsupported superlative ("best", "industry-leading", ...). Needs a human look.

Numbers that are part of names (NAME_TERMS, NAME_PATTERNS) are ignored. Markdown headings are
checked for CLAIM-05 to CLAIM-07 only, since numbered headings ("### 2. Privacy") aren't claims.

Usage:
    python3 scripts/check_claims.py output/drafts/*.md output/drafts/*.html [--facts work/facts.json] [--json]
Exit code 1 if any hard fail.
"""
import argparse
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

MARKER_RE = re.compile(r"\[(F\d{2}(?:\s*,\s*F\d{2})*)\]")
NUM_RE = re.compile(r"(?<![A-Za-z\d.,])\d+(?:[.,]\d+)*")
NAME_TERMS = ["USB-to-RS-485", "RS-485", "AR60-EVK", "AR60-C", "AR60-W", "AR60", "DS-AR60", "IP54", "X/Y"]
NAME_PATTERNS = [r"\bRevision \d+(?:\.\d+)*", r"\bPost \d+\b"]
SUPERLATIVES = ["best", "best-in-class", "industry-leading", "world-class", "unmatched", "unrivaled",
                "revolutionary", "most accurate", "perfect", "game-changing", "cutting-edge", "state-of-the-art"]


def norm(s):
    s = unicodedata.normalize("NFKC", s).replace("−", "-")
    return re.sub(r"\s+", " ", s).strip()


def numbers(s):
    return {n.replace(",", "") for n in NUM_RE.findall(s)}


def sentences(path):
    text = Path(path).read_text(encoding="utf-8")
    if path.endswith((".html", ".htm")):
        text = re.sub(r"(?is)<(script|style|head)\b.*?</\1>", " ", text)
        text = re.sub(r"(?i)<(br|/p|/li|/h\d|/div|/td|/th|/tr|/section|/header|/footer|/a)\b[^>]*>", "\n", text)
        text = re.sub(r"<[^>]+>", " ", text)
        text = html.unescape(text)
    for line in text.split("\n"):
        heading = False
        if not path.endswith((".html", ".htm")):
            heading = bool(re.match(r"\s*#+\s", line))
            line = re.sub(r"^\s*(#+|[-*]|\d+\.)\s+", "", line)  # heading/list markers
            line = re.sub(r"^\d+\.\s+", "", line)  # numbered heading text, e.g. "## 2. Privacy"
            line = re.sub(r"[*_`|]", " ", line)
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\[])", norm(line)):
            if s:
                yield s, heading


def check(path, facts):
    findings = []
    for s, heading in sentences(path):
        cited = [fid.strip() for m in MARKER_RE.findall(s) for fid in m.split(",")]
        bare = MARKER_RE.sub(" ", s)
        for t in NAME_TERMS:
            bare = bare.replace(t, " ")
        for pat in NAME_PATTERNS:
            bare = re.sub(pat, " ", bare)
        nums = set() if heading else numbers(bare)

        def add(rule, sev, msg):
            findings.append({"file": path, "rule": rule, "severity": sev, "message": msg, "sentence": s[:220]})

        for fid in cited:
            if fid not in facts:
                add("CLAIM-03", "hard_fail", f"Unknown fact ID {fid}.")
        known = [facts[f] for f in cited if f in facts]
        if nums and not cited:
            add("CLAIM-01", "hard_fail", f"Number(s) {sorted(nums)} with no fact cited.")
        elif nums:
            allowed = set()
            for f in known:
                allowed |= numbers(norm(f.get("value", "") + " " + f["quote"]))
            extra = sorted(nums - allowed)
            if extra:
                add("CLAIM-02", "hard_fail", f"Number(s) {extra} not in cited facts {cited}.")
        low = bare.lower()
        for f in known:
            quals = f.get("requires_qualifier")
            if quals and not any(q in low for q in quals):
                add("CLAIM-04", "hard_fail", f"{f['id']} needs a qualifier ({' / '.join(quals)}).")
        for f in facts.values():
            for pat in f.get("forbidden_patterns", []):
                if re.search(pat, bare, re.IGNORECASE):
                    add("CLAIM-05", "hard_fail", f"Contradicts {f['id']} ({f['claim']}).")
                    break
        if "\u2014" in s:
            add("CLAIM-06", "hard_fail", "Em dash.")
        for w in SUPERLATIVES:
            if re.search(rf"\b{re.escape(w)}\b", low):
                add("CLAIM-07", "flag", f'Superlative "{w}" needs evidence or removal.')
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--facts", default="work/facts.json")
    ap.add_argument("--json", action="store_true", help="Print findings as JSON.")
    args = ap.parse_args()
    facts = {f["id"]: f for f in json.load(open(args.facts, encoding="utf-8"))["facts"]}
    all_findings = []
    for path in args.files:
        all_findings += check(path, facts)
    if args.json:
        print(json.dumps(all_findings, ensure_ascii=False, indent=2))
    else:
        for f in all_findings:
            print(f"{f['severity'].upper():9} {f['rule']} {Path(f['file']).name}: {f['message']}\n          \"{f['sentence']}\"")
        hard = sum(f["severity"] == "hard_fail" for f in all_findings)
        print(f"{len(args.files)} file(s): {hard} hard fail(s), {len(all_findings) - hard} flag(s)")
    sys.exit(1 if any(f["severity"] == "hard_fail" for f in all_findings) else 0)


if __name__ == "__main__":
    main()
