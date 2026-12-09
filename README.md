# Shortest Path Blitz — Fastest Solver

A single-file Python 3.13 solver (standard library only, no network) for
directed graphs with non-negative integer edge weights.

How it works: the case is read from `/input/<id>.in` in one fast token pass
(`map(int, data.split())`), then Dijkstra's algorithm with `heapq` runs **once
per distinct query source**, stopping as soon as every target of that source
is settled. Answers are exact Python integers (never floats), so totals past
2^53 stay exact. Repeated `(source, target)` pairs share one computed answer.
Zero-weight edges, self-loops, parallel edges, `s == t` (answer 0) and
unreachable targets (answer `-1`) are all handled. Distances live in one
reused array that is reset only over the nodes actually touched, so sources
are cheap even when there are hundreds of them.

Answers are written to `/output/<id>.out`, one integer per query, in input order.

[![Competition](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/m1651/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/m1651/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
