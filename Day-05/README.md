# Day 05: Uninformed Search - Breadth-First Search (BFS) & Uniform-Cost Search (UCS)

**Date:** 2025-06-05  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 3  |  **Navigation:** [< Day-04](../Day-04/README.md) | [Day-06 >](../Day-06/README.md)

## Overview

Uninformed (blind) strategies use only the problem definition. BFS expands the shallowest node first; UCS expands the node with the lowest path cost $g(n)$. Both are implemented on a simplified Romania road map.

## Key Concepts

- **BFS**: FIFO queue. Complete (finite $b$), optimal when all step costs are equal. Time and space $O(b^d)$.
- **UCS**: priority queue ordered by $g(n)$ (Dijkstra's algorithm). Complete and optimal for positive step costs. Complexity $O(b^{1+\lfloor C^*/\epsilon \rfloor})$.
- **Graph search** keeps a *reached* set so repeated states are not re-expanded.
- BFS minimises the **number of steps**; UCS minimises **total cost**. They can disagree.

## Formulas

$\text{BFS time/space} = O(b^d)$

$g(n') = g(n) + c(n, a, n')$

## Worked Walkthrough

Arad to Bucharest:

```
BFS frontier order:  Arad | Zerind Sibiu Timisoara | ... Fagaras -> Bucharest
BFS path: Arad-Sibiu-Fagaras-Bucharest   3 steps, cost 450

UCS pops: Arad(0) Zerind(75) Timisoara(118) Sibiu(140) Oradea(146)
          Rimnicu(220) Fagaras(239) Pitesti(317) Bucharest(418)
UCS path: Arad-Sibiu-Rimnicu-Pitesti-Bucharest   4 steps, cost 418
```
BFS finds the shallowest goal; UCS finds the cheapest.

## Commented Python Code (`ai_agent.py`)

```python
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
```

## Practical Library Usage

`collections.deque` gives O(1) `popleft` for BFS; `heapq.heappush/heappop` implement the UCS priority queue; storing `(cost, path)` tuples makes the heap order by cost first.

## Practice Exercises

1. Modify BFS to return the number of nodes generated. Compare it with UCS on the same query.
2. Add a road Arad-Bucharest with cost 500. Which algorithm's answer changes?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-05): Double-checked the formulas against textbook notation.

> Revision note (2025-06-05): Noted a few edge cases worth testing.

> Revision note (2025-06-05): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-05): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-05): Clarified the complexity discussion.
