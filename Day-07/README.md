# Day 07: Informed Search - Greedy Best-First Search & Heuristic Functions

**Date:** 2025-06-07  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 3  |  **Navigation:** [< Day-06](../Day-06/README.md) | [Day-08 >](../Day-08/README.md)

## Overview

Informed search uses a heuristic $h(n)$ estimating the cost from $n$ to the goal. Greedy best-first search always expands the node that *looks* closest to the goal, i.e. it orders the frontier by $f(n) = h(n)$.

## Key Concepts

- **Heuristic function** $h(n)$: an estimate of the cheapest path cost from $n$ to a goal, with $h(\text{goal}) = 0$.
- **Greedy best-first**: fast and often effective, but neither optimal nor complete on graphs with cycles unless a reached-set is used.
- **Straight-line distance** is a classic route-finding heuristic; **misplaced tiles** and **Manhattan distance** are common 8-puzzle heuristics.
- Worst-case time and space are $O(b^m)$, but a good heuristic cuts this dramatically.

## Formulas

$f(n) = h(n)$

$h_{SLD}(n) = \sqrt{(x_n - x_g)^2 + (y_n - y_g)^2}$

## Worked Walkthrough

Arad to Bucharest using straight-line distance to Bucharest:

```
Expand Arad (366): Sibiu 253, Timisoara 329, Zerind 374  -> pick Sibiu
Expand Sibiu (253): Fagaras 176, Rimnicu 193, Oradea 380  -> pick Fagaras
Expand Fagaras (176): Bucharest 0                         -> goal
Path Arad-Sibiu-Fagaras-Bucharest cost 450  (optimal is 418)
```
Greedy was fast (4 expansions) but missed the cheaper route through Rimnicu and Pitesti.

## Commented Python Code (`ai_agent.py`)

```python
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
```

## Practical Library Usage

`heapq` keeps the frontier ordered by `h`; including `city` in the heap tuple breaks ties deterministically; a `set` tracks visited cities.

## Practice Exercises

1. Replace H with a deliberately bad heuristic and watch the path change.
2. Construct a small graph where greedy best-first gets stuck in a dead end without a visited set.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-07): Double-checked the formulas against textbook notation.

> Revision note (2025-06-07): Noted a few edge cases worth testing.

> Revision note (2025-06-07): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-07): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-07): Clarified the complexity discussion.

> Revision note (2025-06-07): Double-checked the formulas against textbook notation.

> Revision note (2025-06-07): Noted a few edge cases worth testing.
