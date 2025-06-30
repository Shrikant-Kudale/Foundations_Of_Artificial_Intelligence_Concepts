# Day 30: Capstone - A* Grid Navigator & Minimax Tic-Tac-Toe AI Agent Suite

**Date:** 2025-06-30  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 3 and 5  |  **Navigation:** [< Day-29](../Day-29/README.md)

## Overview

The capstone combines two agents from the course: an **informed-search agent** (A* path planning on a grid) and an **adversarial-search agent** (minimax with alpha-beta pruning playing tic-tac-toe). Together they show planning in a single-agent environment and decision making against an opponent.

## Key Concepts

- **A\*** with the admissible, consistent Manhattan heuristic returns a shortest path on the 4-connected maze.
- **Tic-tac-toe** is a small zero-sum game (at most 9! = 362,880 move sequences); full-depth minimax with alpha-beta plays perfectly.
- **Perfect play** in tic-tac-toe always ends in a draw, so AI vs. AI self-play is a quick sanity check on the agent.
- **Agent view**: the maze solver is a goal-based agent; the tic-tac-toe player is a utility-based agent with utility +1 / 0 / -1.

## Formulas

$f(n) = g(n) + h(n)$, $h = |\Delta r| + |\Delta c|$

$\text{MINIMAX}$ with cutoff $\alpha \ge \beta$; values $\in \{+1, 0, -1\}$ for X

## Worked Walkthrough

Maze (S start, G goal): A* detours through the top row, producing a path of 15 moves. Tic-tac-toe self-play:

```
X takes a centre/corner, O replies optimally, and every later move is forced:
perfect play  ->  draw (no winner)
```
Run `ai_agent.py` to print the maze path and the final self-play board.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 30 (Capstone): A* grid navigator + Minimax/alpha-beta Tic-Tac-Toe agent suite."""
import heapq
import math

MAZE = ["S..#....", ".#.#.##.", ".#...#..", ".####.#.", "......#G"]
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def astar(grid):
    """Shortest path on a 4-connected grid using the Manhattan heuristic."""
    cells = {(r, c): ch for r, row in enumerate(grid) for c, ch in enumerate(row)}
    start = next(p for p, ch in cells.items() if ch == "S")
    goal = next(p for p, ch in cells.items() if ch == "G")
    h = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])
    frontier, parent, g = [(h(start), start)], {start: None}, {start: 0}
    while frontier:
        _, cur = heapq.heappop(frontier)
        if cur == goal:
            path = []
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nxt = (cur[0] + dr, cur[1] + dc)
            if cells.get(nxt, "#") != "#" and g[cur] + 1 < g.get(nxt, math.inf):
                g[nxt], parent[nxt] = g[cur] + 1, cur
                heapq.heappush(frontier, (g[nxt] + h(nxt), nxt))
    return None


def winner(b):
    return next((b[i] for i, j, k in LINES if b[i] != " " and b[i] == b[j] == b[k]), None)


def other(p):
    return "O" if p == "X" else "X"


def minimax(b, p, alpha=-math.inf, beta=math.inf):
    """Score from X's view: +1 X wins, -1 O wins, 0 draw (alpha-beta pruned)."""
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    if " " not in b:
        return 0
    best = -math.inf if p == "X" else math.inf
    for i in [i for i, v in enumerate(b) if v == " "]:
        b[i] = p
        s = minimax(b, other(p), alpha, beta)
        b[i] = " "
        if p == "X":
            best, alpha = max(best, s), max(alpha, best, s)
        else:
            best, beta = min(best, s), min(beta, best, s)
        if alpha >= beta:
            break
    return best


def best_move(b, p):
    def score(i):
        b[i] = p
        s = minimax(b, other(p))
        b[i] = " "
        return s
    pick = max if p == "X" else min
    return pick([i for i, v in enumerate(b) if v == " "], key=score)


if __name__ == "__main__":
    path = astar(MAZE)
    print("A* path length:", len(path) - 1, "moves; first steps:", path[:4])
    board, player = [" "] * 9, "X"
    while winner(board) is None and " " in board:
        board[best_move(board, player)] = player
        player = other(player)
    for row in range(3):
        print("|".join(board[row * 3:row * 3 + 3]))
    print("Winner:", winner(board) or "draw")
```

## Practical Library Usage

`heapq` for A*'s open list; `math.inf` as the initial bound; dictionary comprehension builds the cell map; `max`/`min` selected dynamically via `pick = max if player == 'X' else min`.

## Practice Exercises

1. Let O play randomly against the perfect X agent. Confirm X never loses.
2. Add diagonal moves to the maze and switch to the octile heuristic.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-30): Double-checked the formulas against textbook notation.

> Revision note (2025-06-30): Noted a few edge cases worth testing.

> Revision note (2025-06-30): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-30): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-30): Clarified the complexity discussion.
