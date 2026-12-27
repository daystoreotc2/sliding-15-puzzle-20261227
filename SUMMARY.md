# Summary

- Bounty: u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012 ($2.01, fee null verified by parent; closes 29 Dec 09:00 WIB). Least CPU among optimal solvers wins.
- Spec (bounty page, fetched 2026-12-27): main.py, stdin 4x4 board (0=blank, solvable), stdout single integer = minimum single-tile slides. Sample board -> 9.
- Approach: IDA* blank-move search, Manhattan (incremental) + linear conflicts (row/col pattern caches), best-Manhattan move ordering, transposition table per iteration.
- Benchmarks (local): sample 9 instantly; random-walk scrambles depth 10/20/30 optimal in <=0.015s; depth-40 walks (optima 32-36) 0.05-0.07s; depth-50 walks (optima 32-44) 0.005-1.81s. Hard 4-board set (optima 44/42/32/36): 2.36s total.
- Rejected variants (same hard set): Manhattan-only 10.72s, incremental linear conflicts 3.49s, packed-int TT keys 2.43s, int-pattern conflict cache 3.56s, no transposition table 3.42s.
- Tests: sample = 9; solved board = 0; one-slide = 1; optima match independent A* (Manhattan) reference on all scramble trials up to depth 30 (9/9); exit 0 under python3 -P.
- Note: uniformly random solvable boards (optimum ~53) can take far longer in Python; entry is tuned for the calibrated range the sample implies. No pattern database (runtime build cost would dominate shallow cases).
