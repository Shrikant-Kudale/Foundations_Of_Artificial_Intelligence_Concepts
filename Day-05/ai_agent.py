"""Day 05: Uninformed search - Breadth-First Search and Uniform-Cost Search."""
import heapq
from collections import deque

# Weighted undirected road graph (simplified Romania map from Russell & Norvig)
ROADS = {
    "Arad": {"Zerind": 75, "Sibiu": 140, "Timisoara": 118},
    "Zerind": {"Arad": 75, "Oradea": 71},
    "Oradea": {"Zerind": 71, "Sibiu": 151},
    "Sibiu": {"Arad": 140, "Oradea": 151, "Fagaras": 99, "Rimnicu": 80},
    "Timisoara": {"Arad": 118},
    "Fagaras": {"Sibiu": 99, "Bucharest": 211},
    "Rimnicu": {"Sibiu": 80, "Pitesti": 97},
    "Pitesti": {"Rimnicu": 97, "Bucharest": 101},
    "Bucharest": {"Fagaras": 211, "Pitesti": 101},
}


def bfs(start, goal):
    """FIFO frontier: finds the path with the FEWEST edges (ignores weights)."""
    frontier, reached = deque([[start]]), {start}
    while frontier:
        path = frontier.popleft()
        if path[-1] == goal:
            return path
        for nbr in ROADS[path[-1]]:
            if nbr not in reached:
                reached.add(nbr)
                frontier.append(path + [nbr])
    return None


def ucs(start, goal):
    """Priority-queue frontier ordered by path cost g(n): optimal for positive costs."""
    frontier, best = [(0, [start])], {start: 0}
    while frontier:
        cost, path = heapq.heappop(frontier)
        if path[-1] == goal:
            return cost, path
        if cost > best[path[-1]]:
            continue                      # stale queue entry
        for nbr, w in ROADS[path[-1]].items():
            new_cost = cost + w
            if new_cost < best.get(nbr, float("inf")):
                best[nbr] = new_cost
                heapq.heappush(frontier, (new_cost, path + [nbr]))
    return None


def path_cost(path):
    return sum(ROADS[a][b] for a, b in zip(path, path[1:]))


if __name__ == "__main__":
    b = bfs("Arad", "Bucharest")
    print("BFS:", b, "cost =", path_cost(b))
    cost, u = ucs("Arad", "Bucharest")
    print("UCS:", u, "cost =", cost)
