# Day 19: Forward Chaining vs. Backward Chaining in Rule-Based Expert Systems

**Date:** 2025-06-19  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 7  |  **Navigation:** [< Day-18](../Day-18/README.md) | [Day-20 >](../Day-20/README.md)

## Overview

For knowledge bases of **definite (Horn) clauses**, two simple, complete algorithms exist. Forward chaining is *data-driven*: start from known facts and fire rules. Backward chaining is *goal-driven*: start from a query and work back to the facts. Both run in time linear in KB size for propositional Horn clauses.

## Key Concepts

- **Horn clause**: disjunction with at most one positive literal, i.e. $p_1 \wedge \dots \wedge p_k \Rightarrow q$.
- **Forward chaining**: fire every rule whose premises are known, add its conclusion, repeat until the query appears or nothing changes. Good for monitoring and reacting to new data.
- **Backward chaining**: to prove $q$, find a rule concluding $q$ and prove each premise recursively. Good for answering specific questions (focused, avoids irrelevant facts). Prolog works this way.
- **Expert systems** (MYCIN, XCON) were large rule bases of this form with certainty factors.

## Formulas

$\dfrac{p_1 \wedge \dots \wedge p_k \Rightarrow q,\;\; p_1, \dots, p_k}{q}$ (generalised Modus Ponens)

## Worked Walkthrough

Rules: fur => mammal; mammal & eats_meat => carnivore; carnivore & tawny & dark_spots => cheetah. Facts: has_fur, eats_meat, tawny, dark_spots.

```
Forward:  has_fur => mammal ; mammal & eats_meat => carnivore ;
          carnivore & tawny & dark_spots => cheetah        (3 firings)
Backward: prove cheetah?
            prove carnivore? -> prove mammal? -> prove has_fur? (fact) ...
            prove tawny? (fact)  prove dark_spots? (fact)  => true
```
Backward chaining only touched the rules relevant to `cheetah`.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 19: Forward vs. backward chaining on Horn-clause rules."""
RULES = [   # (premises, conclusion)
    (("has_fur",), "mammal"),
    (("gives_milk",), "mammal"),
    (("mammal", "eats_meat"), "carnivore"),
    (("carnivore", "tawny", "dark_spots"), "cheetah"),
    (("carnivore", "tawny", "black_stripes"), "tiger"),
]
FACTS = {"has_fur", "eats_meat", "tawny", "dark_spots"}


def forward_chain(facts, rules):
    """Data-driven: fire any rule whose premises are known until nothing new appears."""
    known, trace = set(facts), []
    changed = True
    while changed:
        changed = False
        for premises, conclusion in rules:
            if conclusion not in known and all(p in known for p in premises):
                known.add(conclusion)
                trace.append(f"{' & '.join(premises)} => {conclusion}")
                changed = True
    return known, trace


def backward_chain(goal, facts, rules, depth=0, seen=None):
    """Goal-driven: prove goal by proving all premises of some rule that concludes it."""
    seen = set() if seen is None else seen
    print("  " * depth + f"prove {goal}?")
    if goal in facts:
        return True
    if goal in seen:
        return False                                  # avoid infinite loops on cycles
    seen = seen | {goal}
    for premises, conclusion in rules:
        if conclusion == goal and all(
                backward_chain(p, facts, rules, depth + 1, seen) for p in premises):
            return True
    return False


if __name__ == "__main__":
    known, trace = forward_chain(FACTS, RULES)
    print("Forward chaining trace:")
    for step in trace:
        print("  ", step)
    print("Derived:", sorted(known - FACTS))
    print("Backward chaining:")
    print("cheetah provable?", backward_chain("cheetah", FACTS, RULES))
    print("tiger provable?", backward_chain("tiger", FACTS, RULES))
```

## Practical Library Usage

Tuples of premises keep rules immutable; sets give fast membership tests for known facts; an indented `print` makes the recursion tree of backward chaining visible; `seen | {goal}` avoids cycles without mutating shared state.

## Practice Exercises

1. Add a rule that creates a cycle (a => b, b => a) and confirm backward chaining terminates.
2. Count rule firings for forward chaining vs. proof steps for backward chaining on the query 'tiger'.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-19): Double-checked the formulas against textbook notation.

> Revision note (2025-06-19): Noted a few edge cases worth testing.

> Revision note (2025-06-19): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-19): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-19): Clarified the complexity discussion.

> Revision note (2025-06-19): Double-checked the formulas against textbook notation.
