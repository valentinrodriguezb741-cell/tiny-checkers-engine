# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/valentinrodriguezb741-cell/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/valentinrodriguezb741-cell/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine in at most 4 KB of Python, built for the make.fun bounty "The strongest checkers engine in 4 KB of Python". `main.py` is the whole engine: negamax alpha-beta with iterative deepening to a fixed 20,000-node budget, a transposition table, capture quiescence, and a piece-square evaluation. Deterministic: fixed node budget, no clock, no randomness. It plays through the env at MAKEFUN_ENV_URL.

Local practice trials against the kit's env server: trial-2 (20k nodes) 6W/13D/5L, even vs depth-8 (rated 1235), estimated Elo ~1150-1200.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=fhet2f86&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
