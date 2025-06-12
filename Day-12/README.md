# Day 12: Alpha-Beta Pruning - Cutting Game Tree Branching Factor ($O(b^{d/2})$)

**Date:** 2025-06-12  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 5  |  **Navigation:** [< Day-11](../Day-11/README.md) | [Day-13 >](../Day-13/README.md)

## Overview

Alpha-beta pruning returns the same result as minimax but skips branches that cannot influence the decision. $\alpha$ is the best value MAX can already guarantee; $\beta$ is the best value MIN can already guarantee. When $\alpha \ge \beta$ the rest of the node is irrelevant.

## Key Concepts

- **Pruning rule**: stop exploring a MAX node once its value $\ge \beta$; stop exploring a MIN node once its value $\le \alpha$.
- **Move ordering** drives the savings: with perfect ordering the cost is $O(b^{d/2})$, i.e. the search can look twice as deep in the same time. With random ordering about $O(b^{3d/4})$.
- Pruning never changes the minimax value of the root.
- Heuristics for ordering: try captures/killer moves first, or use iterative deepening to reuse the previous best move.

## Formulas

$O(b^{d})\;\longrightarrow\;O(b^{d/2})$ with perfect ordering

cutoff if $\alpha \ge \beta$

## Worked Walkthrough

R&N tree again (MAX root over three MIN nodes):

```
A: 3, 12, 8  -> A = 3     alpha(root) = 3
B: 2 ...     -> 2 <= alpha: prune B's remaining leaves 4, 6
C: 14, 5, 2  -> no pruning (the 2 arrives last); C = 2 < alpha, so MAX still prefers A
Root = 3
```
`ai_agent.py` builds a random depth-6, branching-3 tree and prints how many nodes minimax and alpha-beta visit, asserting the same root value.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 12: Alpha-Beta pruning - cutting the effective branching factor to ~sqrt(b)."""
import math
import random


def make_tree(depth, branching):
    """Random game tree as nested lists with integer leaves."""
    if depth == 0:
        return random.randint(-20, 20)
    return [make_tree(depth - 1, branching) for _ in range(branching)]


def minimax(node, maximizing, counter):
    counter[0] += 1                                   # count visited nodes
    if isinstance(node, int):
        return node
    values = [minimax(child, not maximizing, counter) for child in node]
    return max(values) if maximizing else min(values)


def alphabeta(node, maximizing, alpha, beta, counter):
    """alpha = best value MAX can guarantee, beta = best value MIN can guarantee."""
    counter[0] += 1
    if isinstance(node, int):
        return node
    if maximizing:
        value = -math.inf
        for child in node:
            value = max(value, alphabeta(child, False, alpha, beta, counter))
            alpha = max(alpha, value)
            if alpha >= beta:
                break                                 # beta cutoff: MIN will avoid this node
        return value
    value = math.inf
    for child in node:
        value = min(value, alphabeta(child, True, alpha, beta, counter))
        beta = min(beta, value)
        if alpha >= beta:
            break                                     # alpha cutoff: MAX will avoid this node
    return value


if __name__ == "__main__":
    random.seed(42)
    depth, branching = 6, 3
    tree = make_tree(depth, branching)
    mm_count, ab_count = [0], [0]
    mm_value = minimax(tree, True, mm_count)
    ab_value = alphabeta(tree, True, -math.inf, math.inf, ab_count)
    print("Minimax value   :", mm_value, "| nodes:", mm_count[0])
    print("Alpha-beta value:", ab_value, "| nodes:", ab_count[0])
    print("Values equal    :", mm_value == ab_value)
    print("Best-case leaves ~ b^(d/2) =", round(branching ** (depth / 2)))
```

## Practical Library Usage

`math.inf` for the initial bounds; `random.randint` for reproducible random trees (with a seed); a one-element list `counter = [0]` is a simple mutable node counter shared across recursive calls.

## Practice Exercises

1. Sort children best-first before searching. How many more nodes are pruned?
2. Try depth 8 and compare the node counts with b^(d/2).

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-12): Double-checked the formulas against textbook notation.

> Revision note (2025-06-12): Noted a few edge cases worth testing.

> Revision note (2025-06-12): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-12): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-12): Clarified the complexity discussion.

> Revision note (2025-06-12): Double-checked the formulas against textbook notation.
