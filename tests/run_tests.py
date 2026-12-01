#!/usr/bin/env python3
"""Check that the claim checker catches every seeded error and passes the clean drafts.

Usage: python3 tests/run_tests.py
"""
import subprocess
import sys
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = {  # sentence start -> rules that must fire
    "It counts people too, with 99%": {"CLAIM-02", "CLAIM-04"},
    "It counts up to 8 people with 95 %": {"CLAIM-04"},
    "Ceiling or wall mount, and certified": {"CLAIM-05"},
    "The AR60 is FCC certified": {"CLAIM-05"},
    "Runs on 2 W": {"CLAIM-01"},
    "Detects people up to 12 m": {"CLAIM-02"},
    "The best occupancy sensor": {"CLAIM-07"},
    "The AR60 works with any BMS": {"CLAIM-03"},
    "The AR60 sees people who sit still": {"CLAIM-06"},
}


def run(files):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/check_claims.py"), *files, "--json",
                          "--facts", str(ROOT / "work/facts.json")], capture_output=True, text=True)
    return json.loads(out.stdout)


def main():
    failed = 0
    found = run([str(ROOT / "tests/seeded_errors.md")])
    for start, rules in EXPECTED.items():
        got = {f["rule"] for f in found if f["sentence"].startswith(start)}
        missing = rules - got
        print(f"{'PASS' if not missing else 'FAIL'}  {start!r}: expected {sorted(rules)}, got {sorted(got)}")
        failed += bool(missing)
    drafts = sorted(str(p) for p in (ROOT / "output/drafts").iterdir())
    hard = [f for f in run(drafts) if f["severity"] == "hard_fail"]
    print(f"{'PASS' if not hard else 'FAIL'}  clean drafts: {len(hard)} hard fail(s)")
    failed += bool(hard)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
