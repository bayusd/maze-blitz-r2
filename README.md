# Maze Blitz r2 — bitboard BFS + run-jump Dial

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bayusd/maze-blitz-r2/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bayusd/maze-blitz-r2/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Exact shortest-path maze solver in pure Python 3 (stdlib only, 2,004 bytes).

## How it works

- Each maze is parsed into a single Python big integer: one bit per cell,
  row-major with a zero guard bit after every row, so a whole BFS layer is
  four shifts and three ORs on the frontier integer.
- Breadth-first search expands the frontier one layer at a time
  (`(f<<1|f>>1|f<<W|f>>W) & available`), 4 layers unrolled per loop pass.
  The first layer that touches `E` is the exact shortest distance.
- Long single-file corridors (serpentine/spiral) switch to a Dial bucket
  search: from a frontier cell, whole straight runs are filled at once with
  precomputed doubling masks, and only junction cells and `E` are queued,
  at their exact run distances. A wide bucket hands control back to BFS.
- Reads `/input/<id>.in`, writes `/output/<id>.out`; falls back to
  stdin/stdout when `/input` is empty (the listing's sample check).

## Verification

- All 3 public dev cases (`ex1-brief`, `ex2-edges`, `p1-practice`) match
  the reference outputs byte for byte.
- 305-case fuzz against an independent reference BFS: all match.
- Adversarial suite (120x2 / 2x120 corridors, boxed `S`, diagonal-only
  `E`, wrap-around traps, 117x117 serpentine, spiral, open and braided
  120x120, `E` in a walled pocket, 64-maze batches, 17x120x120 max-size):
  all match; max-size test solves in ~12 ms CPU.
- Local bench (CPython 3.12.3, CPU time, 21 rounds x 100 runs):
  dev total trimmed-mean 9,069 us, best-of-runs 8,413 us.
