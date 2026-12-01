# Prompts

## Fact extraction

```
You are extracting facts from a product datasheet for marketing use. You are not writing marketing.

Pages (JSON): {{pages_json}}

List every fact a marketer might use: specs, features, applications, interfaces, limits, compliance,
and what the product does NOT do. For each fact return:
- id: F01, F02, ... in page order
- page: the page number it appears on
- claim: the fact in plain words
- value: the numbers and units only, or "" if none
- quote: text copied EXACTLY from that page, long enough to include every number in value
- requires_qualifier (optional): words that must appear next to the fact, when the value only holds under
  a condition such as test conditions, "typical", or a limited number of targets
- status and forbidden_patterns (optional): for anything pending, planned, or optional, regexes matching
  the ways a draft could overstate it

Include limitations ("not suitable for outdoor use") as facts. Sales teams need them for objections.
Return only JSON: {"source": ..., "document": ..., "facts": [...]}
```

## Positioning

```
Write a positioning and messaging document from these verified facts only: {{facts_json}}

Sections: target segments, the customer problem, positioning statement ("For ... who ..., the ... is
... Unlike ..."), 3 to 4 message pillars with proof points, a persona table, objections with answers,
and a call to action.

End every sentence that states a product claim with its fact IDs in brackets, like [F07]. Market context
needs no IDs but must contain no numbers. Keep every qualifier the facts require. Answer objections
honestly with the limitation facts. No superlatives, no em dashes.
```

## Assets

```
Using the positioning document and the verified facts, write {{asset}}.

- Landing page: hero with one clear promise, 3 benefits, use cases, key specs table, integrator FAQ,
  call to action for the evaluation kit. Single self-contained HTML file.
- One-pager: one A4 page for a sales rep: problem, what it does, who to target, key specs, objection
  handling, next step.
- LinkedIn posts: 3 posts of under 120 words each, for launch, a key benefit, and integrators.

Same citation rules as the positioning document. Reuse its pillars and wording so the kit is consistent.
```
