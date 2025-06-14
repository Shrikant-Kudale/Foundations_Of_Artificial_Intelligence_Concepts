# Day 14: Constraint Satisfaction Problems (CSPs) - Map Coloring & N-Queens Formulation

**Date:** 2025-06-14  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 6  |  **Navigation:** [< Day-13](../Day-13/README.md) | [Day-15 >](../Day-15/README.md)

## Overview

A CSP is defined by variables $X$, domains $D$ and constraints $C$. A solution is a complete, consistent assignment. Representing problems this way lets general-purpose solvers exploit structure, unlike black-box state-space search.

## Key Concepts

- **Formulation**: variables, domains, constraints (unary, binary, global such as *all-different*).
- **Map colouring**: one variable per region, domain = colours, constraint = adjacent regions differ. **N-Queens**: one variable per column, domain = rows, constraints = no shared row or diagonal.
- **Backtracking search**: assign one variable at a time, check consistency, undo on failure (DFS over partial assignments).
- CSPs are commutative: assignment order does not change the solution set, so we only branch on one variable per level.

## Formulas

$|\text{search space}| \le d^n$ for $n$ variables with domain size $d$

Diagonal constraint: $|r_i - r_j| \ne |i - j|$

## Worked Walkthrough

Australia map colouring with 3 colours:

```
WA=red  -> NT=green -> SA=blue -> Q=red -> NSW=green -> V=red -> T=red (unconstrained)
```
Backtracking fails and undoes an assignment whenever `consistent()` finds a neighbouring region with the same colour. 6-queens uses the same code with a different constraint function.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 14: Constraint Satisfaction Problems - map coloring and N-Queens."""


class CSP:
    """Variables, domains and a binary constraint function constraint(A, a, B, b)."""
    def __init__(self, variables, domains, constraint):
        self.variables, self.domains, self.constraint = variables, domains, constraint

    def consistent(self, var, value, assignment):
        return all(self.constraint(var, value, other, val)
                   for other, val in assignment.items())


def backtrack(csp, assignment=None):
    """Depth-first search over partial assignments; undo on failure."""
    assignment = {} if assignment is None else assignment
    if len(assignment) == len(csp.variables):
        return dict(assignment)
    var = next(v for v in csp.variables if v not in assignment)
    for value in csp.domains[var]:
        if csp.consistent(var, value, assignment):
            assignment[var] = value
            result = backtrack(csp, assignment)
            if result:
                return result
            del assignment[var]                       # backtrack
    return None


# --- Map colouring (Australia) ---
BORDERS = {("WA", "NT"), ("WA", "SA"), ("NT", "SA"), ("NT", "Q"), ("SA", "Q"),
           ("SA", "NSW"), ("SA", "V"), ("Q", "NSW"), ("NSW", "V")}
REGIONS = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]


def colour_constraint(a, ca, b, cb):
    adjacent = (a, b) in BORDERS or (b, a) in BORDERS
    return not adjacent or ca != cb


# --- N-Queens: variable = column, value = row ---
def queens_constraint(c1, r1, c2, r2):
    return r1 != r2 and abs(r1 - r2) != abs(c1 - c2)


if __name__ == "__main__":
    australia = CSP(REGIONS, {r: ["red", "green", "blue"] for r in REGIONS}, colour_constraint)
    print("Map colouring:", backtrack(australia))
    n = 6
    queens = CSP(list(range(n)), {c: list(range(n)) for c in range(n)}, queens_constraint)
    solution = backtrack(queens)
    print(f"{n}-Queens rows by column:", [solution[c] for c in range(n)])
```

## Practical Library Usage

`all(...)` with a generator checks every constraint against the partial assignment; `next(...)` selects the first unassigned variable; `del assignment[var]` implements backtracking.

## Practice Exercises

1. Add Tasmania's neighbours (none) and a new region connected to NSW. Does 3-colouring still work?
2. Count how many solutions 6-queens has by continuing the search instead of returning the first one.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-14): Double-checked the formulas against textbook notation.

> Revision note (2025-06-14): Noted a few edge cases worth testing.

> Revision note (2025-06-14): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-14): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-14): Clarified the complexity discussion.
