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

The joke is the loop: panicking that everyone can see the blush is
exactly what deepens it, and the deeper blush feeds the panic. The
closing verdict then reframes that mechanism as a shipped feature --
a mood ring fitted as standard, broadcasting a private feeling to
the room whether its owner wants it shown or not. Hence one star:
the feature works perfectly, and that is the complaint.

## How it runs

```sh
python3 main.py
```

The script first validates the fixed review against the brief:
character cap, word cap, a single line with no double spaces or
stray edge whitespace, plain ASCII, and the star verdict sitting
after the setup rather than up front. It then writes the review
byte for byte, with no trailing newline, to `/output/entry.txt`,
and reads the file back to confirm the stored bytes match exactly.
For a local trial, set `ENTRY_OUTPUT_PATH` to a scratch path and
it writes there instead, leaving the kit location untouched.

## Licence

Released under the MIT licence; see [LICENSE](LICENSE).
