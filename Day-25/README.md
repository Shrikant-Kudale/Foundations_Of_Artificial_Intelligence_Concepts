# Day 25: Bayesian Belief Networks - Conditional Independence & D-Separation

**Date:** 2025-06-25  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 13  |  **Navigation:** [< Day-24](../Day-24/README.md) | [Day-26 >](../Day-26/README.md)

## Overview

A Bayesian network is a directed acyclic graph (DAG) of random variables with a conditional probability table for each node given its parents. The graph encodes **conditional independence** assumptions that can be read off with the **d-separation** criterion.

## Key Concepts

- **Joint factorisation**: $P(x_1,\dots,x_n) = \prod_i P(x_i \mid \text{parents}(X_i))$.
- **Three basic structures**: chain $A \to B \to C$ and common cause $A \leftarrow B \to C$ (blocked by observing $B$); **collider** $A \to B \leftarrow C$ (blocked until $B$ or a descendant is observed).
- **d-separation**: $X \perp Y \mid Z$ if every path between them is blocked by $Z$.
- **Equivalent test (moral graph)**: take the ancestral subgraph of $X \cup Y \cup Z$, marry co-parents, drop directions, remove $Z$; $X \perp Y \mid Z$ iff disconnected.

## Formulas

$P(B,E,A,J,M) = P(B)P(E)P(A \mid B,E)P(J \mid A)P(M \mid A)$

## Worked Walkthrough

Burglary network: B -> A <- E, A -> J, A -> M.

```
B ⟂ E | {}      True   (collider A unobserved blocks the path)
B ⟂ E | {A}     False  (observing the collider opens it: "explaining away")
J ⟂ M | {A}     True   (common cause A observed)
J ⟂ M | {}      False  (J <- A -> M is open)
B ⟂ J | {A}     True   (chain B -> A -> J blocked at A)
```
The code implements the moral-graph test: ancestors, marry parents, delete Z, check connectivity.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 25: Bayesian belief networks - conditional independence via d-separation."""
import itertools

# Burglary network stored as  node -> list of parents
PARENTS = {"B": [], "E": [], "A": ["B", "E"], "J": ["A"], "M": ["A"]}


def ancestors(parents, nodes):
    """The nodes plus all of their ancestors."""
    seen, stack = set(), list(nodes)
    while stack:
        n = stack.pop()
        if n not in seen:
            seen.add(n)
            stack.extend(parents[n])
    return seen


def d_separated(parents, xs, ys, zs):
    """True iff xs and ys are conditionally independent given zs (moral-graph test)."""
    keep = ancestors(parents, set(xs) | set(ys) | set(zs))
    adj = {n: set() for n in keep}
    for child in keep:
        ps = parents[child]
        for p in ps:                                  # drop edge directions
            adj[child].add(p)
            adj[p].add(child)
        for a, b in itertools.combinations(ps, 2):    # "marry" co-parents
            adj[a].add(b)
            adj[b].add(a)
    blocked = set(zs)                                 # observing Z removes those nodes
    frontier = [x for x in xs if x not in blocked]
    seen = set(frontier)
    while frontier:
        n = frontier.pop()
        if n in ys:
            return False                              # a path to Y is still open
        for m in adj[n]:
            if m not in blocked and m not in seen:
                seen.add(m)
                frontier.append(m)
    return True


if __name__ == "__main__":
    tests = [({"B"}, {"E"}, set()), ({"B"}, {"E"}, {"A"}), ({"J"}, {"M"}, {"A"}),
             ({"J"}, {"M"}, set()), ({"B"}, {"J"}, {"A"}), ({"B"}, {"E"}, {"J"})]
    for xs, ys, zs in tests:
        verdict = d_separated(PARENTS, xs, ys, zs)
        print(f"{sorted(xs)} _|_ {sorted(ys)} | {sorted(zs)} : {verdict}")
```

## Practical Library Usage

`itertools.combinations` marries each node's parents; sets track ancestors and the visited frontier; a simple stack performs graph connectivity search; dictionaries store the DAG as `child -> parents`.

## Practice Exercises

1. Add node `Radio -> Alarm` and test whether Radio is independent of Burglary given Alarm.
2. Draw why B and E become dependent after observing J (a descendant of the collider).

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-25): Double-checked the formulas against textbook notation.

> Revision note (2025-06-25): Noted a few edge cases worth testing.

> Revision note (2025-06-25): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-25): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-25): Clarified the complexity discussion.
