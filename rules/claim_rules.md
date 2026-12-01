# Claim rules

What the checker enforces, and why each rule exists in technical marketing.

| Rule | Severity | What it catches | Why it matters |
|---|---|---|---|
| CLAIM-01 | Hard fail | A number with no fact cited | Uncited numbers are how invented specs get published. |
| CLAIM-02 | Hard fail | A number that isn't in the cited facts | Catches rounding up ("99 %") and mixing up two specs. |
| CLAIM-03 | Hard fail | A fact ID that doesn't exist | A citation that points nowhere is worse than none. |
| CLAIM-04 | Hard fail | A qualified spec without its qualifier | "95 % accuracy" is only true for up to 5 people in internal tests. Dropping that turns a fact into a false claim. |
| CLAIM-05 | Hard fail | A forbidden pattern from a pending fact | Calling a pending certification done can stop a shipment or end a deal. |
| CLAIM-06 | Hard fail | Em dash | House style. |
| CLAIM-07 | Flag | Superlatives such as "best" or "industry-leading" | Unprovable claims. Flagged, not failed, because words like "best-fit" are false positives. |

## What the checker can't see

It checks numbers, citations, qualifiers, and known overstatements. It does not understand meaning, so a
human still has to catch:

- A benefit stretched beyond its fact ("never misses anyone" from a detection range).
- An implied competitor comparison ("the only sensor that...").
- A correct fact cited for the wrong sentence, when the sentence has no numbers.
