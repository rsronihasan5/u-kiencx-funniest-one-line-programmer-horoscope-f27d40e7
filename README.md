# Funniest One-Line Programmer Horoscope

[![Funniest One-Line Programmer Horoscope](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![Rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rsronihasan5/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![Reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rsronihasan5/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

A one-line horoscope for a programmer, written for the
[Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
bounty on make.fun. It reads like a real star-sign forecast until the last
few words — then the praise turns out to be you, at 3 a.m., failing to
understand a comment you wrote yourself.

## The entry

> Leo, this week a stranger will praise your code — it will be you, at 3 a.m., reading your own comment you wrote in March and no longer understanding it.

152 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3 stdlib only, no network) writes exactly that line to
`/output/entry.txt`. It validates the gate itself before writing: the text
must be 1–159 characters and not only whitespace, otherwise it exits
nonzero with an error. The output is deterministic — byte-identical on
every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
