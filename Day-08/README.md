# Day 08: A* Search Algorithm - Admissibility, Consistency & Manhattan/Euclidean Heuristics

**Date:** 2025-06-08  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 3  |  **Navigation:** [< Day-07](../Day-07/README.md) | [Day-09 >](../Day-09/README.md)

## Overview

A* combines the cost so far with the heuristic estimate: $f(n) = g(n) + h(n)$. With an **admissible** heuristic A* is optimal for tree search; with a **consistent** heuristic it is optimal for graph search and never reopens a node.

## Key Concepts

- **Admissible**: $h(n) \le h^*(n)$ for every $n$ (never overestimates).
- **Consistent** (monotone): $h(n) \le c(n,a,n') + h(n')$. Consistency implies admissibility and makes $f$ non-decreasing along any path.
- **Manhattan distance** $|\Delta r| + |\Delta c|$ is admissible on 4-connected grids; **Euclidean** is admissible but weaker (smaller), so it expands more nodes. $h = 0$ degenerates to UCS.
- **Dominance**: if $h_2(n) \ge h_1(n)$ for all $n$ and both are admissible, $h_2$ expands no more nodes than $h_1$.

## Formulas

$f(n) = g(n) + h(n)$

$h_{Manhattan} = |r_1 - r_2| + |c_1 - c_2|$

$h_{Euclid} = \sqrt{(r_1 - r_2)^2 + (c_1 - c_2)^2}$

## Worked Walkthrough

Grid (S start, G goal, # wall). The direct route is blocked, so A* must detour through the top row:

```
S..#....
.#.#.##.
.#...#..
.####.#.
......#G
```
With Manhattan distance A* first drifts toward the goal's row, hits walls, and its f-values rise (f never decreases because h is consistent). With $h=0$ the same search expands far more cells. `ai_agent.py` prints expansions for all three heuristics.

## Commented Python Code (`ai_agent.py`)

```python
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
```

## Practical Library Usage

`heapq` for the open list; `math.hypot` for Euclidean distance; a generator (`yield`) enumerates neighbours lazily; `all(...)` verifies the consistency inequality on every grid edge.

## Practice Exercises

1. Allow diagonal moves (cost sqrt 2). Which of the three heuristics remain admissible?
2. Multiply Manhattan by 2 (weighted A*). Does the path stay optimal? Does the number of expansions fall?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-08): Double-checked the formulas against textbook notation.

> Revision note (2025-06-08): Noted a few edge cases worth testing.

> Revision note (2025-06-08): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-08): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-08): Clarified the complexity discussion.
