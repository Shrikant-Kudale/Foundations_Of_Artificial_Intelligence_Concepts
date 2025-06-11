# Day 11: Adversarial Search - Zero-Sum Games & Minimax Decision Algorithm

**Date:** 2025-06-11  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 5  |  **Navigation:** [< Day-10](../Day-10/README.md) | [Day-12 >](../Day-12/README.md)

## Overview

In competitive, turn-taking, deterministic, fully observable games, one player's gain is the other's loss (**zero-sum**). **Minimax** assumes both players play optimally: MAX picks the move maximising the value, MIN picks the move minimising it.

## Key Concepts

- **Game formulation**: initial state, `TO-MOVE(s)`, `ACTIONS(s)`, `RESULT(s,a)`, `IS-TERMINAL(s)`, `UTILITY(s,p)`.
- **Minimax value** of a node is the utility for MAX under optimal play by both sides.
- Complete for finite trees, optimal against an optimal opponent. Time $O(b^m)$, space $O(bm)$ with depth-first evaluation.
- Real games need **depth cutoffs** and **evaluation functions** because $b^m$ is astronomical (chess: $b \approx 35$, $m \approx 80$).

## Formulas

$\text{MINIMAX}(s) = \begin{cases} \text{UTILITY}(s) & \text{terminal} \\ \max_a \text{MINIMAX}(\text{RESULT}(s,a)) & \text{MAX to move} \\ \min_a \text{MINIMAX}(\text{RESULT}(s,a)) & \text{MIN to move} \end{cases}$

## Worked Walkthrough

The classic 3-ply tree:

```
              root (MAX) = 3
        /         |         \
     A (MIN)=3  B (MIN)=2  C (MIN)=2
    3  12  8    2  4  6    14  5  2
```
MIN reduces each branch to its smallest leaf (3, 2, 2); MAX then picks A with value 3. All 13 nodes are visited because there is no pruning yet.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 11: Adversarial search - zero-sum games and the Minimax algorithm."""

# Game tree: a dict maps each internal node to its children.
TREE = {
    "root": ["A", "B", "C"],
    "A": ["A1", "A2", "A3"],
    "B": ["B1", "B2", "B3"],
    "C": ["C1", "C2", "C3"],
}
# Leaves hold the utility for MAX (the zero-sum payoff for MIN is the negative).
UTILITY = {"A1": 3, "A2": 12, "A3": 8, "B1": 2, "B2": 4, "B3": 6,
           "C1": 14, "C2": 5, "C3": 2}

visited = 0


def is_terminal(node):
    return node in UTILITY


def minimax_value(node, maximizing):
    """Value of a node assuming both players play optimally."""
    global visited
    visited += 1
    if is_terminal(node):
        return UTILITY[node]
    values = [minimax_value(child, not maximizing) for child in TREE[node]]
    return max(values) if maximizing else min(values)


def minimax_decision(state):
    """MAX picks the child with the highest MIN-value."""
    return max(TREE[state], key=lambda child: minimax_value(child, False))


if __name__ == "__main__":
    for child in TREE["root"]:
        print(f"value of {child} (MIN to move) =", minimax_value(child, False))
    visited = 0
    move = minimax_decision("root")
    print("MAX's best move:", move, "| nodes visited:", visited)
    print("Root minimax value:", minimax_value("root", True))
```

## Practical Library Usage

Plain dictionaries represent the tree; a module-level counter measures nodes visited; `max(..., key=...)` picks the best child.

## Practice Exercises

1. Add a fourth MAX branch D with leaves 1, 1, 20. Does the decision change?
2. Convert the recursive minimax to return the principal variation (best line of play).

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-11): Double-checked the formulas against textbook notation.

> Revision note (2025-06-11): Noted a few edge cases worth testing.

> Revision note (2025-06-11): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-11): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-11): Clarified the complexity discussion.

> Revision note (2025-06-11): Double-checked the formulas against textbook notation.

> Revision note (2025-06-11): Noted a few edge cases worth testing.
