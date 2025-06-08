"""Day 08: A* search with Manhattan / Euclidean heuristics on a grid."""
import heapq
import math

GRID = ["S..#....",
        ".#.#.##.",
        ".#...#..",
        ".####.#.",
        "......#G"]


def find(ch):
    for r, row in enumerate(GRID):
        for c, cell in enumerate(row):
            if cell == ch:
                return (r, c)


START, GOAL = find("S"), find("G")


def neighbors(pos):
    r, c = pos
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(GRID) and 0 <= nc < len(GRID[0]) and GRID[nr][nc] != "#":
            yield (nr, nc)


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def euclidean(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def zero(a, b):
    return 0          # h = 0 turns A* into uniform-cost search


def astar(h):
    """Returns (path, number of expanded nodes). Frontier ordered by f = g + h."""
    frontier, g, parent = [(h(START, GOAL), START)], {START: 0}, {START: None}
    closed = set()
    while frontier:
        _, pos = heapq.heappop(frontier)
        if pos in closed:
            continue
        closed.add(pos)
        if pos == GOAL:
            path = []
            while pos is not None:
                path.append(pos)
                pos = parent[pos]
            return path[::-1], len(closed)
        for nxt in neighbors(pos):
            if g[pos] + 1 < g.get(nxt, math.inf):
                g[nxt], parent[nxt] = g[pos] + 1, pos
                heapq.heappush(frontier, (g[nxt] + h(nxt, GOAL), nxt))
    return None, len(closed)


def is_consistent(h):
    """Check h(n) <= cost(n, n') + h(n') for every grid edge (step cost = 1)."""
    cells = [(r, c) for r in range(len(GRID)) for c in range(len(GRID[0])) if GRID[r][c] != "#"]
    return all(h(a, GOAL) <= 1 + h(b, GOAL) for a in cells for b in neighbors(a))


if __name__ == "__main__":
    for name, h in [("manhattan", manhattan), ("euclidean", euclidean), ("zero", zero)]:
        path, expanded = astar(h)
        print(f"{name:10s} path length={len(path) - 1} expanded={expanded} "
              f"consistent={is_consistent(h)}")
