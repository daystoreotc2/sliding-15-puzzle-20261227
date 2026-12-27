# Build log

- 2026-12-27: fetched requirements + bounty page; main.py, one 4x4 board in, optimal slide count out, least CPU.
- v1: IDA* Manhattan + linear conflicts (tuple-keyed line caches), incremental Manhattan, move ordering, transposition table. Sample 9; A*-verified optima to depth 30; hard set 2.36s.
- v2 experiment: incremental linear conflicts + packed-int keys: 3.49s — rejected.
- Variant sweep: packed keys alone 2.43s, int-pattern cache 3.56s, no TT 3.42s, Manhattan-only 10.72s — all rejected.
- Final: v1 design retained with benchmark notes in code. Re-verified sample/solved/one-slide.
