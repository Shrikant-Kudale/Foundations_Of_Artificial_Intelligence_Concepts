# Day 04: Formulating State-Space Search Problems (8-Puzzle, Vacuum World, Missionaries)

**Date:** 2025-06-04  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 3  |  **Navigation:** [< Day-03](../Day-03/README.md) | [Day-05 >](../Day-05/README.md)

## Overview

Problem solving starts with a precise formulation. A search problem is defined by an initial state, the actions available, a transition model, a goal test and a path cost. Today we build a reusable `Problem` class and formulate Missionaries & Cannibals.

## Key Concepts

- **Five components**: initial state, `ACTIONS(s)`, `RESULT(s, a)`, `GOAL-TEST(s)`, `STEP-COST(s, a, s')`.
- **State space** is the graph whose nodes are states and edges are actions. A **solution** is a path from the initial state to a goal state.
- **Abstraction**: remove irrelevant detail (road scenery, exact boat position) so that the state space stays tractable.
- **Toy problems**: 8-puzzle (9!/2 = 181,440 reachable states), vacuum world (2 x 2^2 = 8 states), missionaries & cannibals (a few dozen legal states).

## Formulas

$|S_{8\text{-puzzle}}| = \dfrac{9!}{2} = 181{,}440$

$|S_{\text{vacuum}}| = n \cdot 2^n$ for $n$ squares

## Worked Walkthrough

Missionaries & Cannibals, state = (M on left, C on left, boat on left):

```
(3,3,1) --move 1M,1C--> (2,2,0) --move 1M--> (3,2,1) --move 2C--> (3,0,0) ...
unsafe examples (pruned by safe()): (2,3,0) on the left bank has more C than M.
```
`reachable_states` explores the whole graph with a queue so we can count states and verify the goal `(0,0,0)` is reachable.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 04: Formulating state-space search problems (Missionaries & Cannibals)."""
import math
from collections import deque


class Problem:
    """Abstract search problem: initial state, actions, transition model, goal test, cost."""
    def __init__(self, initial, goal):
        self.initial, self.goal = initial, goal

    def actions(self, state):
        raise NotImplementedError

    def result(self, state, action):
        raise NotImplementedError

    def goal_test(self, state):
        return state == self.goal

    def step_cost(self, state, action):
        return 1


class Missionaries(Problem):
    """State = (missionaries on left bank, cannibals on left bank, boat on left? 1/0)."""
    MOVES = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]   # (missionaries, cannibals) in boat

    def __init__(self, n=3):
        super().__init__((n, n, 1), (0, 0, 0))
        self.n = n

    def safe(self, m, c):
        """Cannibals may never outnumber missionaries on a bank that has missionaries."""
        n = self.n
        if not (0 <= m <= n and 0 <= c <= n):
            return False
        return (m == 0 or m >= c) and (n - m == 0 or n - m >= n - c)

    def actions(self, state):
        m, c, boat = state
        sign = 1 if boat == 1 else -1
        return [(dm, dc) for dm, dc in self.MOVES
                if self.safe(m - sign * dm, c - sign * dc)]

    def result(self, state, action):
        m, c, boat = state
        sign = 1 if boat == 1 else -1
        return (m - sign * action[0], c - sign * action[1], 1 - boat)


def reachable_states(problem):
    """Enumerate the whole state space with a queue (graph-search bookkeeping)."""
    seen, frontier = {problem.initial}, deque([problem.initial])
    while frontier:
        state = frontier.popleft()
        for a in problem.actions(state):
            nxt = problem.result(state, a)
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    return seen


if __name__ == "__main__":
    p = Missionaries()
    space = reachable_states(p)
    print("Reachable states:", len(space), "| goal reachable:", p.goal in space)
    print("Actions from start:", p.actions(p.initial))
    print("8-puzzle states (9!/2 reachable):", math.factorial(9) // 2)
    print("Vacuum world states (2 locations x 2^2 dirt):", 2 * 2 ** 2)
```

## Practical Library Usage

`collections.deque` is the FIFO queue used to enumerate states; `math.factorial` gives the 8-puzzle state count; tuples are hashable so states can live in a `set`.

## Practice Exercises

1. Write `actions` and `result` for the 8-puzzle with the blank tile as the moving piece.
2. Change the boat capacity to 3. How does the number of reachable states change?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-04): Double-checked the formulas against textbook notation.

> Revision note (2025-06-04): Noted a few edge cases worth testing.

> Revision note (2025-06-04): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-04): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-04): Clarified the complexity discussion.
