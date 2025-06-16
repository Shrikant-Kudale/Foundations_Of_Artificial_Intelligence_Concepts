# Day 16: Constraint Propagation - Forward Checking & AC-3 Arc Consistency

**Date:** 2025-06-16  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 6  |  **Navigation:** [< Day-15](../Day-15/README.md) | [Day-17 >](../Day-17/README.md)

## Overview

Constraint propagation prunes domains *before and during* search. Forward checking removes inconsistent values from neighbours after each assignment. AC-3 enforces **arc consistency** across the whole constraint graph.

## Key Concepts

- **Arc consistency**: $X_i$ is arc-consistent with $X_j$ if every value in $D_i$ has some supporting value in $D_j$ that satisfies the constraint.
- **AC-3**: keep a queue of arcs; `REVISE` removes unsupported values; when $D_i$ shrinks, re-queue arcs $(X_k, X_i)$. Worst case $O(n^2 d^3)$ for $n$ variables.
- **Forward checking**: after assigning $X = v$, delete $v$ from the domains of unassigned neighbours; backtrack at once if any domain empties.
- Arc consistency alone may not solve a CSP, but it detects many dead ends cheaply. Combining it with search is called MAC (maintaining arc consistency).

## Formulas

$\text{REVISE}(X_i, X_j)$ removes $x \in D_i$ if $\nexists\, y \in D_j: (x,y) \in C_{ij}$

AC-3 worst case: $O(e\,d^3)$ for $e$ arcs

## Worked Walkthrough

Pre-assign WA = red on the Australia map:

```
queue holds arcs like (NT, WA), (SA, WA), ...
REVISE(NT, WA): NT loses red     -> D(NT) = {green, blue}; re-queue (Q, NT), (SA, NT)
REVISE(SA, WA): SA loses red     -> D(SA) = {green, blue}
... propagation continues until no domain changes
```
Forward checking then handles each new assignment: assigning NT=green removes green from SA and Q immediately.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 16: Constraint propagation - Forward Checking and AC-3 arc consistency."""
import copy
from collections import deque

NEIGHBORS = {
    "WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"], "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": [],
}
COLORS = ["red", "green", "blue"]


def revise(domains, xi, xj):
    """Delete values of xi with no supporting value in xj (constraint: xi != xj)."""
    removed = False
    for x in list(domains[xi]):
        if not any(x != y for y in domains[xj]):
            domains[xi].remove(x)
            removed = True
    return removed


def ac3(domains):
    """Enforce arc consistency; returns False if some domain becomes empty."""
    queue = deque((xi, xj) for xi in NEIGHBORS for xj in NEIGHBORS[xi])
    while queue:
        xi, xj = queue.popleft()
        if revise(domains, xi, xj):
            if not domains[xi]:
                return False
            for xk in NEIGHBORS[xi]:
                if xk != xj:
                    queue.append((xk, xi))            # xi changed: recheck its neighbours
    return True


def forward_check(domains, var, value):
    """Assign var=value and prune it from every neighbour's domain."""
    new = copy.deepcopy(domains)
    new[var] = [value]
    for n in NEIGHBORS[var]:
        if value in new[n]:
            new[n].remove(value)
        if not new[n]:
            return None                               # wipe-out: backtrack immediately
    return new


def solve(domains, assignment=None):
    assignment = {} if assignment is None else assignment
    if len(assignment) == len(NEIGHBORS):
        return dict(assignment)
    var = min((v for v in NEIGHBORS if v not in assignment), key=lambda v: len(domains[v]))
    for value in domains[var]:
        new = forward_check(domains, var, value)
        if new is not None:
            assignment[var] = value
            result = solve(new, assignment)
            if result:
                return result
            del assignment[var]
    return None


if __name__ == "__main__":
    domains = {v: list(COLORS) for v in NEIGHBORS}
    domains["WA"] = ["red"]                           # a pre-assigned value
    print("AC-3 consistent:", ac3(domains))
    print("Domains after AC-3:", domains)
    print("Solution:", solve(domains))
```

## Practical Library Usage

`collections.deque` is the AC-3 arc queue; `copy.deepcopy` snapshots domains so backtracking restores them cleanly; `any(...)` tests for a supporting value.

## Practice Exercises

1. Pre-assign SA=red and WA=red and show AC-3 detects the contradiction.
2. Replace forward checking with full MAC (run AC-3 after every assignment).

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-16): Double-checked the formulas against textbook notation.

> Revision note (2025-06-16): Noted a few edge cases worth testing.

> Revision note (2025-06-16): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-16): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-16): Clarified the complexity discussion.
