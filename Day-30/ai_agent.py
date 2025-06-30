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
