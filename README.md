# Shortest Path Blitz — Fastest Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/giber76/shortest-path-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/giber76/shortest-path-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Python 3.13, standard library only. Reads one case from `/input/<id>.in`,
writes one answer per query to `/output/<id>.out`.

## Approach

- One fast parse of the whole input file (`bytes.split()` + `map(int, ...)`).
- Adjacency as lists of `(neighbour, weight)` tuples.
- Queries grouped by source; one Dijkstra run per distinct source, with
  answers cached per `(source, target)` pair, so repeated query pairs are free.
- Each Dijkstra stops as soon as every target asked from that source is
  settled — it never searches past the last target.
- The distance array is allocated once and reset only over touched nodes, so
  a test with hundreds of sources never pays a fresh O(N) list per source.
- Exact Python integers throughout: path totals can exceed 2^53.

## Files

- `main.py` — the whole solver, run by Python 3.13 with no arguments.
