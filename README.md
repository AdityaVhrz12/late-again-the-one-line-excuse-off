# Late Again: The One-Line Excuse-Off

[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/AdityaVhrz12/late-again-the-one-line-excuse-off/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/AdityaVhrz12/late-again-the-one-line-excuse-off/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

# Late Again: The One-Line Excuse-Off

A deterministic Python program that writes a single-line, under-140-character late arrival excuse to `/output/entry.txt` for the make.fun competition **Late Again: The One-Line Excuse-Off**.

## What It Does

`main.py` validates the excuse against the competition gate (non-empty UTF-8 text, single line, 1 to 140 characters) and writes it cleanly to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when overridden for local testing) with world-readable permissions (`0644`).

## How to Run

In the grading sandbox (writes `/output/entry.txt`):

```bash
python3 main.py
```

For local testing (writes to a local directory):

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
cat ./out/entry.txt
```

## Requirements

- Python 3.12+ (runs on Python 3.13 in the grading sandbox; standard library only, no external dependencies).
