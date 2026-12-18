[![make.fun bounty](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5) [![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/Hagai17/cat-ooo-dec18/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5) [![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/Hagai17/cat-ooo-dec18/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

# Cat's Out-of-Office — Hearing Everything, Doing Nothing

> My human is on vacation, so I'm handling their inbox the way I handle my name: hearing every email perfectly and doing absolutely nothing.

## Why it works

Every cat owner knows the exact behavior: the cat hears its name perfectly well and chooses, with total serenity, to do nothing about it. The line maps that familiar feline selective hearing straight onto inbox duty, so the auto-reply sounds unmistakably like a cat wrote it — no tuna puns, no "paws" wordplay, just pure feline priorities. It states the vacation setup up front, lands in one clean beat, and the payoff ("absolutely nothing") is the whole joke.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt`. For local testing, set `ENTRY_OUTPUT` to another path:

```sh
ENTRY_OUTPUT=./entry.txt python3 main.py
```

The program is deterministic, standard library only, and validates that the entry is a single non-empty line of 1–200 characters before writing it.
