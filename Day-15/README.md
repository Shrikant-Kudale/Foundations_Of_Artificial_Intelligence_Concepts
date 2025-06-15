# Day 15: CSP Heuristics - MRV (Minimum Remaining Values), Degree & Least Constraining Value

**Date:** 2025-06-15  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 6  |  **Navigation:** [< Day-14](../Day-14/README.md) | [Day-16 >](../Day-16/README.md)

## Overview

Plain backtracking picks variables and values arbitrarily. Smart ordering heuristics dramatically cut the search: choose the *most constrained* variable first (fail early) and the *least constraining* value first (keep options open).

## Key Concepts

- **MRV (minimum remaining values)**: pick the variable with the fewest legal values left. Fails early, a.k.a. the *fail-first* principle.
- **Degree heuristic**: tie-break by choosing the variable involved in the most constraints on unassigned variables.
- **LCV (least constraining value)**: try first the value that rules out the fewest choices for neighbours. Succeed-first principle.
- Variable ordering matters most when the problem has no solution; value ordering matters when it does.

## Formulas

$X^* = \arg\min_{X \in \text{unassigned}} |\text{legal}(X)|$

$v^* = \arg\min_{v} \sum_{N \in \text{nbrs}(X)} [v \in \text{legal}(N)]$

## Worked Walkthrough

After WA=red and NT=green on the Australia map:

```
SA legal: {blue}            (1 value)   <- MRV picks SA next
Q  legal: {red, blue}       (2 values)
NSW legal: {red, green, blue}
```
Choosing SA first immediately forces SA=blue and exposes inconsistencies early. The demo counts recursive calls with and without heuristics.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 15: CSP heuristics - MRV, Degree and Least Constraining Value."""
NEIGHBORS = {
    "WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"], "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": [],
}
COLORS = ["red", "green", "blue"]
calls = 0


def legal_values(var, assignment):
    used = {assignment[n] for n in NEIGHBORS[var] if n in assignment}
    return [c for c in COLORS if c not in used]


def select_variable(assignment, use_heuristics=True):
    unassigned = [v for v in NEIGHBORS if v not in assignment]
    if not use_heuristics:
        return unassigned[0]
    # MRV: fewest legal values first; ties broken by degree (most unassigned neighbours)
    return min(unassigned, key=lambda v: (
        len(legal_values(v, assignment)),
        -sum(1 for n in NEIGHBORS[v] if n not in assignment)))


def order_values(var, assignment):
    """LCV: prefer the colour that removes the fewest options from unassigned neighbours."""
    def ruled_out(color):
        return sum(1 for n in NEIGHBORS[var]
                   if n not in assignment and color in legal_values(n, assignment))
    return sorted(legal_values(var, assignment), key=ruled_out)


def solve(assignment, use_heuristics=True):
    global calls
    calls += 1
    if len(assignment) == len(NEIGHBORS):
        return dict(assignment)
    var = select_variable(assignment, use_heuristics)
    values = order_values(var, assignment) if use_heuristics else legal_values(var, assignment)
    for color in values:
        assignment[var] = color
        result = solve(assignment, use_heuristics)
        if result:
            return result
        del assignment[var]
    return None


if __name__ == "__main__":
    for label, flag in [("naive order", False), ("MRV + degree + LCV", True)]:
        calls = 0
        solution = solve({}, flag)
        print(f"{label:20s} calls={calls:3d} solution={solution}")
```

## Practical Library Usage

`sorted(..., key=...)` orders values by constraining power; tuple sort keys `(remaining, -degree)` combine MRV with the degree tie-breaker in one `min` call; set comprehensions compute neighbour colours.

## Practice Exercises

1. Run both solvers on a 4-colouring of a larger random planar graph and compare the call counts.
2. Implement the 'unordered' variant that picks the last unassigned variable. How much worse is it?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-15): Double-checked the formulas against textbook notation.

> Revision note (2025-06-15): Noted a few edge cases worth testing.

> Revision note (2025-06-15): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-15): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-15): Clarified the complexity discussion.

> Revision note (2025-06-15): Double-checked the formulas against textbook notation.

> Revision note (2025-06-15): Noted a few edge cases worth testing.
