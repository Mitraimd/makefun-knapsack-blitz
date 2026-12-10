[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Mitraimd/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Mitraimd/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz: Fastest Solver Wins

Entry for make.fun bounty **0/1 Knapsack Blitz: Fastest Solver Wins**
($2 total, 1st $1.20, 2nd $0.50, 3rd $0.30, 3 places paid) — 4,920
submissions at scan time (10 Dec 2026, ~15:40 WIB). Deadline: Sat 12 Dec
2026, 05:00 WIB.
Bounty: https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313

## What it does

Exact 0/1 knapsack solver, Python 3.13, standard library only, no network.
Reads T cases from stdin (`N W`, then N lines of weight/value), writes one
line per case with the maximum achievable total value.

Method per case (all exact, no heuristics):
- zero-weight positive-value items are always taken and banked first
- everything fits → sum of values
- N ≤ 34 → meet-in-the-middle with Pareto pruning
- else capacity DP, value DP, or sparse Pareto-frontier DP — whichever is
  cheapest for that case's dimensions

## Run & verify

```sh
printf '3\n3 50\n10 60\n20 100\n30 120\n1 10\n5 7\n4 10\n2 3\n3 4\n4 5\n5 6\n' | python3 main.py
# → 220, 7, 13
```

Verified: sample output correct; 80 random small cases (incl. zero weights
and zero values) match a brute-force solver exactly; N=200/W=10000 and
N=34 MITM cases run in ~0.03 s each locally.
