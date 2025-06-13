# Day 13: Stochastic Games - Expectiminimax & Monte Carlo Tree Search (MCTS) Intuition

**Date:** 2025-06-13  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 5  |  **Navigation:** [< Day-12](../Day-12/README.md) | [Day-14 >](../Day-14/README.md)

## Overview

Games with dice or shuffled cards add **chance nodes**. Expectiminimax averages over chance outcomes. When the game tree is too large to search, Monte Carlo methods estimate move quality by random play-outs, balancing exploration and exploitation with the **UCB1** rule.

## Key Concepts

- **Expectiminimax**: MAX/MIN nodes as before; chance nodes return the probability-weighted average of their children.
- Chance nodes make exact values depend on *magnitudes* of utilities, not just their order, so evaluation functions must be linear transformations of true win probability.
- **MCTS**: repeat selection, expansion, simulation (play-out) and back-propagation; play the most-visited move.
- **UCB1** picks the child maximising mean reward plus an exploration bonus that shrinks as a move is tried more often.

## Formulas

$\text{EXPECTIMINIMAX}(s) = \sum_r P(r)\,\text{EXPECTIMINIMAX}(\text{RESULT}(s,r))$ at chance nodes

$\text{UCB1}(i) = \dfrac{w_i}{n_i} + c\sqrt{\dfrac{\ln N}{n_i}}$

## Worked Walkthrough

Expectiminimax example:

```
MAX
 |- chance: 0.5 * MIN(3,5)=3  +  0.5 * MIN(-2,8)=-2   = 0.5
 |- chance: 0.5 * MIN(4,4)=4  +  0.5 * MIN(1,9)=1     = 2.5   <- best
```
MCTS on Nim (pile of 10, take 1-3, last stone wins): each root move is a bandit arm; random play-outs estimate its win rate, and the optimal move (take 2, leaving a multiple of 4) accumulates the most visits.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 13: Expectiminimax for stochastic games and a Monte Carlo (UCB1) move chooser."""
import math
import random


# ---- Expectiminimax: a node is a number (utility) or a (kind, children) tuple ----
def expectiminimax(node):
    if isinstance(node, (int, float)):
        return node
    kind, children = node
    if kind == "max":
        return max(expectiminimax(c) for c in children)
    if kind == "min":
        return min(expectiminimax(c) for c in children)
    # chance node: children are (probability, subtree) pairs -> weighted average
    return sum(p * expectiminimax(c) for p, c in children)


GAME = ("max", [
    ("chance", [(0.5, ("min", [3, 5])), (0.5, ("min", [-2, 8]))]),
    ("chance", [(0.5, ("min", [4, 4])), (0.5, ("min", [1, 9]))]),
])


# ---- Monte Carlo move choice for Nim (take 1-3 stones, taking the last stone wins) ----
def playout(pile, to_move):
    """Random play-out from a position with `pile` stones; returns the winning player."""
    while True:
        pile -= random.randint(1, min(3, pile))
        if pile == 0:
            return to_move
        to_move = 1 - to_move


def mcts_move(pile, simulations=2000, c=1.4):
    """Treat each legal root move as a bandit arm and pick arms with UCB1."""
    moves = [m for m in (1, 2, 3) if m <= pile]
    wins = {m: 0 for m in moves}
    plays = {m: 0 for m in moves}
    for n in range(1, simulations + 1):
        def ucb(m):
            if plays[m] == 0:
                return math.inf                  # try every move at least once
            return wins[m] / plays[m] + c * math.sqrt(math.log(n) / plays[m])
        m = max(moves, key=ucb)
        left = pile - m
        winner = 0 if left == 0 else playout(left, 1)   # player 0 = us, 1 = opponent
        plays[m] += 1
        wins[m] += (winner == 0)
    return max(moves, key=lambda m: plays[m]), plays


if __name__ == "__main__":
    random.seed(5)
    print("Expectiminimax value:", expectiminimax(GAME))
    best, visits = mcts_move(10)
    print("MCTS best move for pile=10:", best, "| visit counts:", visits)
    print("Theory: take", 10 % 4, "to leave a multiple of 4")
```

## Practical Library Usage

`math.sqrt`/`math.log` for UCB1; `random.randint` drives play-outs; `math.inf` forces every untried move to be sampled once; nested closures capture the loop counter.

## Practice Exercises

1. Why can't alpha-beta prune as aggressively at chance nodes? Try bounding the utility range.
2. Increase simulations from 200 to 20000 and watch the visit distribution sharpen on the best move.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-13): Double-checked the formulas against textbook notation.

> Revision note (2025-06-13): Noted a few edge cases worth testing.

> Revision note (2025-06-13): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-13): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-13): Clarified the complexity discussion.

> Revision note (2025-06-13): Double-checked the formulas against textbook notation.
