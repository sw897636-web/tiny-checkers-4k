# tiny-checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sw897636-web/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sw897636-web/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python: iterative-deepening alpha-beta over a
fixed node budget, capture quiescence, transposition table, killer/history
move ordering, and a material plus piece-square evaluation. It plays the
house ladder through the env at `MAKEFUN_ENV_URL`, one game after another,
deterministically — no clock, no randomness.

## Run it

```sh
python3 -P -s main.py
```

## The size rule

- `main.py` is the whole engine: at most 4,096 bytes as committed, Python
  3.13, standard library only. It reads, imports and execs no other file
  in the repository.
- The whole repository snapshot is at most 8,192 bytes, and no file is
  over 4,096 bytes.

## The clock

Search is sized by nodes, never by time, so a trial's replay plays the
same moves. Each move stays well inside the 10 s move limit and the trial
well inside its 360 s clock.
