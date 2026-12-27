import sys
sys.setrecursionlimit(10000)

# Minimum number of single-tile slides to solve a 4x4 sliding puzzle.
# IDA* over blank moves with Manhattan distance + linear conflicts.
# The board is a flat list of 16 ints mutated in place; Manhattan is
# maintained incrementally, linear conflicts are cached per row/column
# pattern, and a transposition table prunes states revisited at a
# worse or equal depth within one iteration.  Locally benchmarked
# variants (Manhattan-only, incremental conflicts, packed-int keys,
# no transposition table) were all slower on hard boards; see
# SUMMARY.md.

# MD[tile][pos]: Manhattan distance of tile from its goal cell.
MD = [[0] * 16 for _ in range(16)]
for tile in range(1, 16):
    gr, gc = divmod(tile - 1, 4)
    for pos in range(16):
        r, c = divmod(pos, 4)
        MD[tile][pos] = abs(r - gr) + abs(c - gc)

# MOVES[blank] = positions the blank can swap with.
MOVES = []
for pos in range(16):
    r, c = divmod(pos, 4)
    ns = []
    if r > 0:
        ns.append(pos - 4)
    if r < 3:
        ns.append(pos + 4)
    if c > 0:
        ns.append(pos - 1)
    if c < 3:
        ns.append(pos + 1)
    MOVES.append(tuple(ns))

_row_cache = {}
_col_cache = {}

def row_conflicts(r, a, b, c, d):
    # 2 per linear conflict: tiles in their goal row, reversed order.
    key = (r, a, b, c, d)
    v = _row_cache.get(key)
    if v is None:
        tiles = [t for t in (a, b, c, d) if t and (t - 1) // 4 == r]
        v = 0
        for i in range(len(tiles)):
            gi = (tiles[i] - 1) % 4
            for j in range(i + 1, len(tiles)):
                if gi > (tiles[j] - 1) % 4:
                    v += 2
        _row_cache[key] = v
    return v

def col_conflicts(c, a, b, d, e):
    key = (c, a, b, d, e)
    v = _col_cache.get(key)
    if v is None:
        tiles = [t for t in (a, b, d, e) if t and (t - 1) % 4 == c]
        v = 0
        for i in range(len(tiles)):
            gi = (tiles[i] - 1) // 4
            for j in range(i + 1, len(tiles)):
                if gi > (tiles[j] - 1) // 4:
                    v += 2
        _col_cache[key] = v
    return v

def heuristic(board, md):
    return (md
            + row_conflicts(0, board[0], board[1], board[2], board[3])
            + row_conflicts(1, board[4], board[5], board[6], board[7])
            + row_conflicts(2, board[8], board[9], board[10], board[11])
            + row_conflicts(3, board[12], board[13], board[14], board[15])
            + col_conflicts(0, board[0], board[4], board[8], board[12])
            + col_conflicts(1, board[1], board[5], board[9], board[13])
            + col_conflicts(2, board[2], board[6], board[10], board[14])
            + col_conflicts(3, board[3], board[7], board[11], board[15]))

def solve(board):
    blank = board.index(0)
    md0 = sum(MD[t][i] for i, t in enumerate(board) if t)
    bound = heuristic(board, md0)
    if bound == 0:
        return 0
    seen = {}
    INF = 10 ** 9

    def dfs(blank, g, md, prev_blank):
        h = heuristic(board, md)
        f = g + h
        if f > bound:
            return f
        if h == 0:
            return -1  # solved at depth g == bound
        key = bytes(board)
        old = seen.get(key)
        if old is not None and old <= g:
            return INF
        seen[key] = g
        cands = []
        for nb in MOVES[blank]:
            if nb == prev_blank:
                continue
            tile = board[nb]
            cands.append((md + MD[tile][blank] - MD[tile][nb], nb, tile))
        cands.sort()
        next_bound = INF
        for nmd, nb, tile in cands:
            board[blank] = tile
            board[nb] = 0
            t = dfs(nb, g + 1, nmd, blank)
            board[nb] = tile
            board[blank] = 0
            if t == -1:
                return -1
            if t < next_bound:
                next_bound = t
        return next_bound

    while True:
        seen.clear()
        t = dfs(blank, 0, md0, -1)
        if t == -1:
            return bound
        bound = t

def main():
    nums = list(map(int, sys.stdin.buffer.read().split()))
    if len(nums) < 16:
        print(0)
        return
    print(solve(nums[:16]))

if __name__ == "__main__":
    main()
