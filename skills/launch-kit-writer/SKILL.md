---
name: launch-kit-writer
description: Turns a product datasheet PDF into a launch kit (positioning, landing page, sales one-pager, LinkedIn posts) where every spec is cited to its datasheet page and checked by script. Use when asked to write launch or sales content from a datasheet.
---

# Launch kit writer

Turns one datasheet PDF into four launch assets. The rule that drives every step: **a claim only goes
into an asset if it traces to a verified fact, and every fact traces to a quote on a datasheet page.**

## Inputs

- A datasheet PDF in `input/`.
- Optional: target segments or a positioning brief from the user. If none is given, derive segments from
  the datasheet's applications section and say so.

## Steps

1. **Extract pages.**
   `python3 scripts/extract_pages.py input/<datasheet>.pdf --out work/pages.json`

2. **Extract facts.** Read `work/pages.json` and write `work/facts.json` using the prompt in
   `references/prompts.md` § Fact extraction. One fact per claim a marketer might use. Each fact has an
   `id` (F01, F02, ...), `page`, `claim`, `value`, and a `quote` copied exactly from that page's text.
   - If a value only holds under a condition (test conditions, "typical", "up to N people"), add
     `requires_qualifier` with the words that must travel with it.
   - If something is pending, planned, or optional, add `"status": "pending"` and `forbidden_patterns`
     for the ways a draft could overstate it. See `rules/claim_rules.md`.

3. **Verify facts.** `python3 scripts/verify_facts.py`. Every quote must be on its cited page and every
   number in a value must be in its quote. Fix and rerun until it passes. Never edit a quote to match a
   value you wanted; fix the value.

4. **Positioning first.** Write `output/drafts/positioning.md` with the prompt in § Positioning: segments,
   problem, positioning statement, message pillars with proof points, persona table, objections, CTA.
   The other assets reuse its pillars, so they stay consistent.

5. **Assets.** Write `landing-page.html`, `one-pager.html`, and `linkedin-posts.md` in `output/drafts/`
   with the prompt in § Assets. Every sentence with a product claim ends with its fact markers, like
   `[F07]` or `[F06, F28]`. General market context (how PIR sensors work, why cameras raise privacy
   concerns) needs no marker, but must not contain numbers.

6. **Check claims.** `python3 scripts/check_claims.py output/drafts/*`. Rules CLAIM-01 to CLAIM-07 are
   listed in the script header and in `rules/claim_rules.md`.
   - Fix every hard fail by changing the draft, not the facts. Rerun until there are none.
   - Show the user every flag with your recommendation. Flags never block, because they are often false
     positives.

7. **Human review.** The checker proves numbers and qualifiers, not meaning. Ask the user to read the
   drafts for claims the script can't see: an implied comparison with a competitor, a benefit stretched
   beyond the fact, or a tone problem. Do not call the kit final before this.

8. **Render.** `python3 scripts/render.py output/drafts --out output/final` turns markers into page
   citations. Print the one-pager to PDF if asked.

## Never

- Never add a number, certification, or comparison that is not in `work/facts.json`.
- Never drop a qualifier to make a sentence shorter.
- Never fix a failing check by loosening the checker or editing facts to match the draft.
