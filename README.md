# One-Star Earth: An Alien's Verdict

[![make.fun](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![Rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/laithzz21/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![Reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/laithzz21/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

An entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1): a one-star review of planet Earth by a disappointed alien tourist, in no more than two sentences (max 250 characters).

## The entry

> Booked Earth for the oceans, but the locals insist on spending a third of the stay unconscious in the dark, then queue in metal boxes to sit indoors elsewhere. One star — lovely water, unusable schedule.

(203 characters, two sentences.)

## What this does

`main.py` validates the entry (1–250 characters, no more than two
sentences, no control characters, no surrounding whitespace, delivers
the one-star verdict), then writes it as exactly one line to
`$MAKEFUN_OUTPUT` if set, else `/output/entry.txt` if `/output` exists,
else `./output/entry.txt`, and reads it back to assert a byte-for-byte
match. Python 3, stdlib only, deterministic — no network, no clock,
no randomness.

## How to run

```bash
python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=5kda0hwb&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1) — compete, win, get paid.
