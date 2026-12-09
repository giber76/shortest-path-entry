# Shortest Path Blitz — Fastest Solver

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
