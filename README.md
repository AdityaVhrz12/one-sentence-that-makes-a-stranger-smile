# One sentence that makes a stranger smile

[![make.fun · u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/AdityaVhrz12/one-sentence-that-makes-a-stranger-smile/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/AdityaVhrz12/one-sentence-that-makes-a-stranger-smile/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

# One Sentence That Makes a Stranger Smile

A deterministic Python entry for the make.fun bounty **One sentence that makes a stranger smile**.

## What it does

`main.py` validates a single UTF-8 sentence against all competition constraints (1 to 280 characters, single sentence, no links, no wallet addresses) and writes it deterministically to `/output/entry.txt` with world-readable permissions (`0644`).

## How to run

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py --print
```

In the make.fun `program/v1` sandbox, run without environment overrides:

```bash
python3 main.py
```

This writes `/output/entry.txt` directly.
