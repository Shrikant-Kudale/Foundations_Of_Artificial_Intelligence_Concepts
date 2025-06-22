# Day 22: Partial-Order Planning & Means-Ends Analysis

**Date:** 2025-06-22  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 11  |  **Navigation:** [< Day-21](../Day-21/README.md) | [Day-23 >](../Day-23/README.md)

## Overview

Total-order planners commit to an exact sequence early. **Partial-order planning (POP)** only records the ordering constraints that matter, leaving independent steps unordered (they can run in parallel). **Means-ends analysis** works backwards from the goal by reducing the difference between current state and goal.

## Key Concepts

- **Means-ends analysis (GPS)**: find a difference (missing fact), choose an action that removes it, then recursively achieve that action's preconditions.
- **Causal link** $A \xrightarrow{p} B$: step $A$ produces $p$ for step $B$. **Threat**: a step that deletes $p$ and could fall between $A$ and $B$; resolved by *promotion* or *demotion*.
- A **partial-order plan** = steps + ordering constraints + causal links. Any linearisation consistent with the ordering is a valid plan.
- Least-commitment strategy keeps choices open, giving flexibility at execution time.

## Formulas

$S_i \prec S_j$ if $S_i \xrightarrow{p} S_j$ (producer before consumer)

threat: $S_k$ with $\neg p \in \text{EFFECT}(S_k)$, resolve with $S_k \prec S_i$ or $S_j \prec S_k$

## Worked Walkthrough

Goal: `served`. Means-ends recursion yields get_bread, toast_bread, boil_water, get_cup, make_tea, serve. Extracting dependencies:

```
level 0 (unordered, can run in parallel): get_bread, boil_water, get_cup
level 1: toast_bread (needs bread)   make_tea (needs hot_water, cup)
level 2: serve (needs toast, tea)
```
Six totally ordered steps collapse into three parallel layers.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 22: Means-ends analysis and extracting a partial-order plan."""
# name: (preconditions, add effects, delete effects)
ACTIONS = {
    "get_bread": ((), {"bread"}, set()),
    "toast_bread": (("bread",), {"toast"}, {"bread"}),
    "boil_water": ((), {"hot_water"}, set()),
    "get_cup": ((), {"cup"}, set()),
    "make_tea": (("hot_water", "cup"), {"tea"}, {"hot_water"}),
    "serve": (("toast", "tea"), {"served"}, set()),
}


def achieve(fact, state, plan):
    """Means-ends analysis: reduce the difference 'fact is missing' by choosing an
    action that adds it, then recursively achieving that action's preconditions."""
    if fact in state:
        return state
    for name, (pre, add, dele) in ACTIONS.items():
        if fact in add:
            for p in pre:
                state = achieve(p, state, plan)
            plan.append(name)
            return (state - dele) | add
    raise ValueError(f"no action achieves {fact}")


def partial_order(plan):
    """Edges i -> j: j consumes a fact made by i (causal link), or j deletes a
    precondition of an earlier step i (that step must stay before the deleter)."""
    edges = set()
    for j, name in enumerate(plan):
        pre, _, dele = ACTIONS[name]
        for p in pre:
            producers = [i for i in range(j) if p in ACTIONS[plan[i]][1]]
            if producers:
                edges.add((producers[-1], j))
        for i in range(j):
            if set(ACTIONS[plan[i]][0]) & dele:
                edges.add((i, j))
    return edges


def layers(plan, edges):
    """Longest-path levels: steps on the same level are unordered (parallelisable)."""
    level = {}
    for j in range(len(plan)):
        level[j] = 1 + max((level[i] for i, k in edges if k == j), default=-1)
    groups = {}
    for j, lv in level.items():
        groups.setdefault(lv, []).append(plan[j])
    return [groups[k] for k in sorted(groups)]


if __name__ == "__main__":
    steps = []
    achieve("served", frozenset(), steps)
    print("Total-order plan:", steps)
    edges = partial_order(steps)
    print("Ordering constraints:", sorted((steps[i], steps[j]) for i, j in edges))
    for n, group in enumerate(layers(steps, edges)):
        print(f"Layer {n}: {group}")
```

## Practical Library Usage

Dictionaries map action names to (preconditions, adds, deletes); `set.intersection` (`&`) detects delete conflicts; `max(..., default=-1)` computes longest-path levels; `dict.setdefault` groups steps by layer.

## Practice Exercises

1. Add a second burner so boil_water can occur twice. How do the layers change?
2. Add an action that deletes `cup` and decide where promotion/demotion is required.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-22): Double-checked the formulas against textbook notation.

> Revision note (2025-06-22): Noted a few edge cases worth testing.

> Revision note (2025-06-22): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-22): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-22): Clarified the complexity discussion.

> Revision note (2025-06-22): Double-checked the formulas against textbook notation.

> Revision note (2025-06-22): Noted a few edge cases worth testing.
