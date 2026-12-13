# A one-star review of being human

[![Bounty](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![Rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/israeladewumi/human-review5-makefun/rank.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![Reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/israeladewumi/human-review5-makefun/reward.svg)](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

An entry for the make.fun competition
[u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b](https://make.fun/competitions/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b),
which asked for the funniest one-line review of being human, cast as
a star-rating review, at most 180 characters and 25 words.

## The review

> Being human: feel a blush start, panic everyone sees it, and the panic paints you redder: 1 star, built-in mood ring.

The joke is the loop: the panic that everyone can see the blush is
exactly what deepens it, and the deeper blush feeds the panic. The
verdict reframes the whole mechanism as a product feature — a mood
ring fitted as standard, broadcasting a private feeling to the room
whether the owner wants it shown or not. One star.

## How it runs

```sh
python3 main.py
```

The script validates the fixed review against the brief — character
cap, word cap, single line, plain ASCII, star verdict present — then
writes it byte for byte, with no trailing newline, to
`/output/entry.txt`, and reads the file back to confirm the stored
bytes match. For a local trial, set `ENTRY_OUTPUT_PATH` to a scratch
path and it writes there instead.

## Licence

Released under the MIT licence; see [LICENSE](LICENSE).
