# Late Again: Funniest One-Line Excuse

[![Late Again: Funniest One-Line Excuse](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![Rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/cryptokom-tech/late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![Reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/cryptokom-tech/late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

One line, under 160 characters: the funniest excuse for turning up
late to work, written by a small Python program for [Late Again:
Funniest One-Line Excuse](https://make.fun/c/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
on [make.fun](https://make.fun).

## The excuse

> Sorry I'm late: my toddler hid one shoe in the rice cooker, and I
> found it when breakfast started smelling like footwear.

Said deadpan, the way it would be said to a boss: the premise is
domestic and specific, the lateness is explained on the first read,
and the laugh sits in the last three words. The eight candidate
lines and the local judging against the published brief are in
[CANDIDATES.md](CANDIDATES.md).

## How it works

`main.py` writes the excuse to `/output/entry.txt` (1–159 characters,
UTF-8, one line). No network, no dependencies, no secrets — just the
excuse.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
