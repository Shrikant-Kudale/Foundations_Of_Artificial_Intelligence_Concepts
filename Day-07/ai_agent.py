"""Day 07: Greedy Best-First Search and heuristic functions."""
import heapq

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
# Heuristic h(n): straight-line distance to Bucharest (km)
H = {"Arad": 366, "Zerind": 374, "Oradea": 380, "Sibiu": 253, "Timisoara": 329,
     "Fagaras": 176, "Rimnicu": 193, "Pitesti": 100, "Bucharest": 0}


def greedy_best_first(start, goal):
    """Frontier ordered ONLY by h(n): f(n) = h(n)."""
    frontier, visited, expanded = [(H[start], start, [start])], set(), []
    while frontier:
        _, city, path = heapq.heappop(frontier)
        if city in visited:
            continue
        visited.add(city)
        expanded.append(city)
        if city == goal:
            return path, expanded
        for nbr in ROADS[city]:
            if nbr not in visited:
                heapq.heappush(frontier, (H[nbr], nbr, path + [nbr]))
    return None, expanded


def cheapest_cost(start, goal):
    """Dijkstra, used only to compare against the greedy answer."""
    frontier, best = [(0, start)], {start: 0}
    while frontier:
        cost, city = heapq.heappop(frontier)
        if city == goal:
            return cost
        for nbr, w in ROADS[city].items():
            if cost + w < best.get(nbr, float("inf")):
                best[nbr] = cost + w
                heapq.heappush(frontier, (cost + w, nbr))
    return None


def path_cost(path):
    return sum(ROADS[a][b] for a, b in zip(path, path[1:]))


if __name__ == "__main__":
    path, expanded = greedy_best_first("Arad", "Bucharest")
    print("Greedy path:", path, "cost =", path_cost(path))
    print("Expansion order:", expanded)
    print("Optimal cost  :", cheapest_cost("Arad", "Bucharest"))
