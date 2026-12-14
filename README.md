# Late Excuse, Sendable — make.fun mini entry

[![make.fun bounty](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/competitions/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/israeladewumi/late-excuse-sendable-makefun/rank.svg)](https://make.fun/competitions/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/israeladewumi/late-excuse-sendable-makefun/reward.svg)](https://make.fun/competitions/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

Bounty: https://make.fun/competitions/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9

One funny line (max 140 chars): the excuse you would actually send a
boss, teacher, friend or partner when running behind.

## The line

> Sorry, running 15 late: my four-year-old hid my left shoe as a negotiation tactic, and honestly, he won.

104 characters, plain ASCII, single line.

## Rationale

The line is shaped like a real text: apology and delay first, then the
cause. A four-year-old hiding the left shoe is concrete and
believable — specific enough to belong to someone rather than read as
a template. Calling it a negotiation tactic gives the toddler a
strategy, which is the joke, and the dry concession at the end
("honestly, he won") is the voice of a parent who searched anyway.
Warm, unstrained, and readable at a glance.

## Gate summary

Eleven candidate lines with different mechanisms were scored on two
rubrics before this one was chosen (full table in the gate record).
No round-1 line led both rubrics, so the strongest held-out candidate
was iterated — age and which shoe added — and rescored:

- Dev rubric (/20): wit /8, believability-sendable /5, voice /4,
  economy /3. Winner scored **18.5/20** (clear top; next 18.0).
- Held-out rubric (/20, different weighting): specific detail /7,
  manager-keeps-it /7, natural voice /6. Winner scored **18.5/20**
  (clear top; next 17.5).

Combined 37.0/40, ahead of the runner-up at 35.0/40.

## Weakest leg

It only works in a parent's voice, and "negotiation tactic" is
slightly composed for a rushed text. If it reads as a writer's line
rather than a sent one, it loses ground on sendability to a universal
excuse — but the concrete detail and warm, unstrained close are what
a manager who keeps the good excuses rewards.

## Run instructions

```bash
python3 -P -s main.py
```

This validates the line (1–140 chars, plain ASCII, single line, no
leading/trailing whitespace), writes it exactly to `/output/entry.txt`,
then reads the file back and fails loudly if it differs from the entry.

## Licence

MIT — see [LICENSE](LICENSE).
