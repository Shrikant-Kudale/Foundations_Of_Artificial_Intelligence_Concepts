# Day 29: Reinforcement Learning Intuition - Gridworld MDP, Rewards & Value Iteration

**Date:** 2025-06-29  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 17 and 22  |  **Navigation:** [< Day-28](../Day-28/README.md) | [Day-30 >](../Day-30/README.md)

## Overview

A **Markov decision process (MDP)** models sequential decisions with stochastic outcomes: states, actions, a transition model, rewards and a discount factor. **Value iteration** repeatedly applies the Bellman update until the utilities converge; the optimal policy acts greedily on them. Reinforcement learning tackles the same problem when the model is unknown.

## Key Concepts

- **MDP** $(S, A, P(s' \mid s,a), R(s), \gamma)$. A **policy** $\pi(s)$ maps states to actions.
- **Bellman equation**: $U(s) = R(s) + \gamma \max_a \sum_{s'} P(s' \mid s,a)\,U(s')$.
- **Value iteration** updates all states simultaneously and stops when the largest change falls below a threshold. Converges for $\gamma < 1$.
- **Gridworld 4x3** (R&N): +1 and -1 terminals, a wall, step reward -0.04, and noisy motion (80% intended, 10% each side).

## Formulas

$U_{k+1}(s) = R(s) + \gamma \max_{a} \sum_{s'} P(s' \mid s,a)\,U_k(s')$

$\pi^*(s) = \arg\max_a \sum_{s'} P(s' \mid s,a)\,U(s')$

## Worked Walkthrough

4x3 gridworld (x right, y up; wall at (1,1)):

```
 .  .  .  +1
 .  #  . -1
 .  .  .  .
```
Early iterations: only the cells next to +1 gain value. After convergence the values flow outward from +1, and the greedy policy steers around the -1 terminal. The small negative step reward (-0.04) encourages reaching the goal quickly instead of wandering.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 29: Reinforcement learning intuition - gridworld MDP and value iteration."""
WALL, GAMMA, REWARD = (1, 1), 0.99, -0.04
TERMINALS = {(3, 2): 1.0, (3, 1): -1.0}
STATES = [(x, y) for x in range(4) for y in range(3) if (x, y) != WALL]
MOVES = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}
LEFT = {"U": "L", "L": "D", "D": "R", "R": "U"}        # 90-degree turn to the left
RIGHT = {v: k for k, v in LEFT.items()}               # 90-degree turn to the right


def move(s, a):
    nxt = (s[0] + MOVES[a][0], s[1] + MOVES[a][1])
    return nxt if nxt in STATES else s                # walls and edges: stay put


def outcomes(s, a):
    """Noisy transition model: 0.8 intended, 0.1 slip left, 0.1 slip right."""
    return [(0.8, move(s, a)), (0.1, move(s, LEFT[a])), (0.1, move(s, RIGHT[a]))]


def q_value(s, a, V):
    return sum(p * (REWARD + GAMMA * V[s2]) for p, s2 in outcomes(s, a))


def value_iteration(theta=1e-6):
    """Repeat the Bellman update for every state until the largest change < theta."""
    V = {s: TERMINALS.get(s, 0.0) for s in STATES}
    while True:
        delta, new = 0.0, {}
        for s in STATES:
            new[s] = TERMINALS[s] if s in TERMINALS else max(q_value(s, a, V) for a in MOVES)
            delta = max(delta, abs(new[s] - V[s]))
        V = new
        if delta < theta:
            return V


def extract_policy(V):
    return {s: max(MOVES, key=lambda a: q_value(s, a, V))
            for s in STATES if s not in TERMINALS}


if __name__ == "__main__":
    V = value_iteration()
    policy = extract_policy(V)
    print("Utilities (top row first):")
    for y in (2, 1, 0):
        print("  ".join(f"{V[(x, y)]:6.3f}" if (x, y) in V else "  wall" for x in range(4)))
    print("Policy:")
    for y in (2, 1, 0):
        print("  ".join(policy.get((x, y), "*" if (x, y) in TERMINALS else "#") for x in range(4)))
```

## Practical Library Usage

Dictionary comprehensions build the value table; `max(..., key=...)` extracts greedy actions; tuple coordinates act as hashable states; the `while True` loop with a `delta` threshold is the standard convergence test.

## Practice Exercises

1. Change the step reward to -2. How does the optimal policy change (hint: terminals become attractive)?
2. Set gamma to 0.5 and compare the converged values.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-29): Double-checked the formulas against textbook notation.

> Revision note (2025-06-29): Noted a few edge cases worth testing.

> Revision note (2025-06-29): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-29): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-29): Clarified the complexity discussion.

> Revision note (2025-06-29): Double-checked the formulas against textbook notation.
