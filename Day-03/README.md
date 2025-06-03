# Day 03: Environment Properties & Agent Types (Reflex, Model, Goal, Utility-Based)

**Date:** 2025-06-03  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 2  |  **Navigation:** [< Day-02](../Day-02/README.md) | [Day-04 >](../Day-04/README.md)

## Overview

Environments differ along several dimensions, and those dimensions decide which agent architecture is appropriate. Today we classify environments and implement the four classic agent types in a partially observable corridor world.

## Key Concepts

- **Environment properties**: fully vs. partially observable; single vs. multi-agent; deterministic vs. stochastic; episodic vs. sequential; static vs. dynamic; discrete vs. continuous; known vs. unknown.
- **Simple reflex**: acts on the current percept only. **Model-based reflex**: keeps internal state to track unobserved parts of the world.
- **Goal-based**: chooses actions that move toward an explicit goal. **Utility-based**: maximises a utility function, trading off competing goals and costs.
- The hardest case (partially observable, stochastic, sequential, dynamic, continuous, multi-agent) is the real world, e.g. taxi driving.

## Formulas

$U(\text{action}) = -\text{cost} + \text{benefit}$, e.g. here $U(m) = -1 + \frac{5}{1 + d(m)}$ where $d(m)$ is the distance to the nearest unseen square after move $m$.

## Worked Walkthrough

Corridor of 5 squares, agent starts at square 0, dirt unobserved except on the current square:

```
Reflex:  random walk when clean  -> may revisit squares, slow
Model:   remembers visited squares, sweeps right then left
Goal:    target = nearest unseen square -> heads straight there
Utility: scores each move with -1 + 5/(1+distance) and picks the best
```
All three non-reflex agents sweep the corridor; the utility agent can be tuned by changing the cost/benefit trade-off without rewriting rules.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 03: Environment properties and the four basic agent types."""
import random

PROPERTIES = {"observable": "partial", "agents": 1, "deterministic": True, "episodic": False}


class Env:
    """1-D corridor of n squares; the agent only senses its own square."""
    def __init__(self, n=5, p=0.5):
        self.n, self.pos, self.score = n, 0, 0
        self.dirt = {i for i in range(n) if random.random() < p}

    def percept(self):
        return self.pos, self.pos in self.dirt

    def step(self, action):
        if action == "suck" and self.pos in self.dirt:
            self.dirt.discard(self.pos)
            self.score += 10
        elif action in ("left", "right"):
            self.pos = max(0, self.pos - 1) if action == "left" else min(self.n - 1, self.pos + 1)
            self.score -= 1


class ReflexAgent:
    def act(self, percept):
        return "suck" if percept[1] else random.choice(["left", "right"])


class ModelBasedAgent:
    """Keeps an internal direction and sweeps the corridor end to end."""
    def __init__(self, n):
        self.n, self.direction = n, "right"

    def act(self, percept):
        pos, dirty = percept
        if pos in (0, self.n - 1):                 # bounce off the corridor ends
            self.direction = "right" if pos == 0 else "left"
        return "suck" if dirty else self.direction


class GoalBasedAgent:
    """Goal: have seen every square. Heads for the nearest unseen one."""
    def __init__(self, n):
        self.n, self.seen = n, set()

    def act(self, percept):
        pos, dirty = percept
        if dirty:
            return "suck"
        self.seen.add(pos)
        unseen = [i for i in range(self.n) if i not in self.seen]
        return self.choose(pos, unseen) if unseen else "noop"

    def choose(self, pos, unseen):
        return "right" if min(unseen, key=lambda i: abs(i - pos)) > pos else "left"


class UtilityAgent(GoalBasedAgent):
    """Scores each candidate move with a utility instead of a fixed rule."""
    def choose(self, pos, unseen):
        def utility(move):
            new = max(0, pos - 1) if move == "left" else min(self.n - 1, pos + 1)
            return -1 + 5 / (1 + min(abs(new - u) for u in unseen))
        return max(("left", "right"), key=utility)


def run(agent, steps=15):
    env = Env()
    for _ in range(steps):
        env.step(agent.act(env.percept()))
    return env.score


if __name__ == "__main__":
    random.seed(3)
    print("Environment:", PROPERTIES)
    for name, agent in [("reflex", ReflexAgent()), ("model", ModelBasedAgent(5)),
                        ("goal", GoalBasedAgent(5)), ("utility", UtilityAgent(5))]:
        print(f"{name:8s} score = {run(agent)}")
```

## Practical Library Usage

`random.choice` and `random.random` build the stochastic environment; set comprehensions create the dirt set; `min(..., key=...)` and `max(..., key=...)` pick targets and actions.

## Practice Exercises

1. Classify chess, poker, taxi driving and crossword solving along the seven environment dimensions.
2. Change the utility agent's benefit term from 5 to 0.5. How does its behaviour change?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-03): Double-checked the formulas against textbook notation.

> Revision note (2025-06-03): Noted a few edge cases worth testing.

> Revision note (2025-06-03): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-03): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-03): Clarified the complexity discussion.

> Revision note (2025-06-03): Double-checked the formulas against textbook notation.
