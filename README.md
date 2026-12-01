# Datasheet to launch kit

A Claude Code skill that turns one product datasheet into a launch kit: positioning, a landing page, a sales
one-pager, and LinkedIn posts. Every spec in the kit is cited to its datasheet page, and a script blocks
any number, qualifier, or certification claim the datasheet doesn't support.

Built by [Dragana Cosic](https://draganacosic.pro) with Claude Code.

> **About the data:** the AR60 Presence Radar and Acme Sensing are fictional. The 4-page datasheet in
> `input/` was written for this demo, so it can be published without copyright or confidentiality issues.

## The problem

In hardware marketing, the expensive mistakes are small ones:

- A spec rounded up, or two specs merged into one: "counts 8 people with 95 % accuracy" when 95 % was only
  measured with up to 5 people.
- A qualifier dropped to make a headline shorter: "typical", "in internal tests", "after testing".
- A pending certification described as done. In a sales deck, that can end a deal.

AI makes drafting fast, and it makes these mistakes faster. This skill keeps the speed and adds a paper trail.

## How it works

| Step | What happens | Done by |
|---|---|---|
| 1. Extract pages | Datasheet PDF to normalized text per page | `extract_pages.py` |
| 2. Extract facts | 40 facts, each with a page and an exact quote, plus qualifiers and forbidden claims | Claude |
| 3. Verify facts | Every quote must be on its cited page; every value must match its quote | `verify_facts.py` |
| 4. Positioning | Segments, positioning statement, pillars, personas, objections | Claude |
| 5. Assets | Landing page, one-pager, posts, with a fact ID after every claim | Claude |
| 6. Check claims | 7 rules: uncited numbers, wrong numbers, dropped qualifiers, overstated certifications | `check_claims.py` |
| 7. Human review | Meaning, tone, and implied comparisons the script can't see | You |
| 8. Render | Fact IDs become page citations; one-pager prints to PDF | `render.py` |

The model writes; scripts verify. Nothing reaches `output/final/` with an unresolved hard fail.

## The kit

View every asset live (hover a page citation to see the datasheet quote behind it):

| Asset | Live | Draft with fact IDs |
|---|---|---|
| Source datasheet | [AR60-datasheet.pdf](https://draganas84.github.io/datasheet-to-launch-kit/input/AR60-datasheet.pdf) | |
| Positioning and messaging | [positioning](https://draganas84.github.io/datasheet-to-launch-kit/output/final/positioning.html) | [drafts/positioning.md](output/drafts/positioning.md) |
| Landing page | [landing page](https://draganas84.github.io/datasheet-to-launch-kit/output/final/landing-page.html) | [drafts/landing-page.html](output/drafts/landing-page.html) |
| Sales one-pager | [web](https://draganas84.github.io/datasheet-to-launch-kit/output/final/one-pager.html) · [PDF](https://draganas84.github.io/datasheet-to-launch-kit/output/final/one-pager.pdf) | [drafts/one-pager.html](output/drafts/one-pager.html) |
| LinkedIn posts | [posts](https://draganas84.github.io/datasheet-to-launch-kit/output/final/linkedin-posts.html) | [drafts/linkedin-posts.md](output/drafts/linkedin-posts.md) |

Verified facts: [work/facts.json](work/facts.json).

## Does the checker work?

`tests/seeded_errors.md` plants nine mistakes a marketing draft typically makes. `tests/run_tests.py`
confirms each one is caught and the real drafts pass:

| Planted error | Caught by |
|---|---|
| "99% accuracy" (datasheet says 95 %) | CLAIM-02 wrong number, CLAIM-04 dropped qualifier |
| "Counts up to 8 people with 95 % accuracy" (two specs merged) | CLAIM-04 dropped qualifier |
| "Certified for Europe and the US" (FCC is pending) | CLAIM-05 forbidden claim |
| "FCC certified" | CLAIM-05 forbidden claim |
| "Runs on 2 W" with no source | CLAIM-01 uncited number |
| "Up to 12 m" (datasheet says 8 m) | CLAIM-02 wrong number |
| "The best occupancy sensor" | CLAIM-07 superlative flag |
| A citation to a fact that doesn't exist | CLAIM-03 unknown fact |
| An em dash | CLAIM-06 house style |

## What went wrong while building it

- **The checker missed an overstated certification.** "Certified for Europe and the US" passed at first,
  because the rule only looked for the word "FCC". The seeded test caught the gap, and the forbidden
  patterns now cover the claim without naming the certification.
- **The checker failed correct copy.** Its first run on the positioning draft returned 5 hard fails, all
  false: numbered headings ("### 2. Privacy by design") and the datasheet revision number read as uncited
  specs. Headings and document names are now exempt from the number rule.
- **A false-positive flag.** The superlative rule flagged the one-pager heading "Best-fit customers". It's
  a flag, not a fail, for exactly this reason. The heading became "Who to target".
- **PDF text isn't what you see.** The PDF stores "office" with a single "ffi" ligature character, so a
  quote copied from the visible page wouldn't match the raw extracted text. The extractor normalizes text
  before any matching.

## Running it

Requires Python 3.9+ and `pypdf` (`pip install pypdf`). The full pipeline runs in
[Claude Code](https://claude.com/claude-code): copy `skills/launch-kit-writer` into `.claude/skills/`, put
a datasheet in `input/`, and ask Claude for a launch kit.

Run the scripts on their own:

```bash
python3 scripts/extract_pages.py input/AR60-datasheet.pdf --out work/pages.json
python3 scripts/verify_facts.py
python3 scripts/check_claims.py output/drafts/*
python3 tests/run_tests.py
python3 scripts/render.py output/drafts --out output/final
```

## Repo structure

```
skills/launch-kit-writer/   SKILL.md and prompts
rules/claim_rules.md        what each check enforces and why
scripts/                    extract, verify, check, render
input/                      fictional datasheet (PDF and HTML source)
work/                       extracted pages and verified facts
output/drafts/              assets with fact IDs
output/final/               assets with page citations
tests/                      seeded errors and test runner
```
