# Tiny Checkers — a 4KB Python checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kui123456789/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kui123456789/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in at most 4,096 bytes of Python, written
for the make.fun bounty `tiny-checkers-01-run-20261201`. `main.py` is the whole
engine: it plays the house ladder through the env at `MAKEFUN_ENV_URL`, up to
24 games a trial.

## How it plays

- Correct move generation for OpenSpiel-dialect checkers: compulsory captures,
  multi-jumps with the same piece, crowning ends the move, no flying kings.
- Alpha-beta search with iterative deepening to a fixed node budget per move
  (never a clock, so a replayed trial plays the same moves), a transposition
  table, capture-first move ordering, and quiescence through forced captures.
- Evaluation: material (man 100, king 175) plus piece-square terms for men
  (advancement, centre, back-rank guard) and kings (centralisation), a term
  that makes the side ahead more ahead as pieces come off, and a nudge away
  from the 40-ply no-capture draw when ahead.

## Files

- `main.py` — the engine (standard library only, ≤ 4,096 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — claim file naming the owner's Solana wallet
