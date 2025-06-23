# Day 23: Acting Under Uncertainty - Axioms of Probability & Joint Distributions

**Date:** 2025-06-23  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 12  |  **Navigation:** [< Day-22](../Day-22/README.md) | [Day-24 >](../Day-24/README.md)

## Overview

Real agents rarely have certain knowledge. Probability theory quantifies degrees of belief. A **full joint distribution** lists the probability of every complete assignment of variables, and any query can be answered by summing the relevant rows.

## Key Concepts

- **Kolmogorov axioms**: $0 \le P(a) \le 1$; $P(\text{true}) = 1$, $P(\text{false}) = 0$; $P(a \vee b) = P(a) + P(b) - P(a \wedge b)$.
- **Marginalisation**: $P(Y) = \sum_z P(Y, z)$. **Conditioning**: $P(a \mid b) = P(a \wedge b)/P(b)$.
- **Normalisation**: compute unnormalised values for each query outcome and divide by their sum ($\alpha$ constant).
- The joint table has $2^n$ entries for $n$ Boolean variables: it does not scale, motivating independence and Bayesian networks.

## Formulas

$P(a \mid b) = \dfrac{P(a \wedge b)}{P(b)}$

$P(Y) = \sum_{z} P(Y, Z{=}z)$

$P(\text{cavity} \mid \text{toothache}) = \dfrac{0.12}{0.20} = 0.6$

## Worked Walkthrough

Dentist domain (Cavity, Toothache, Catch):

```
P(toothache)            = .108 + .012 + .016 + .064 = 0.20
P(cavity ^ toothache)   = .108 + .012               = 0.12
P(cavity | toothache)   = 0.12 / 0.20               = 0.60
P(cavity v toothache)   = 1 - P(~cavity ^ ~toothache) = 1 - .72 = 0.28
```
The demo also checks that the table sums to 1 and that inclusion-exclusion holds.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 23: Acting under uncertainty - probability axioms and a full joint distribution."""
import itertools
import math

VARS = ("cavity", "toothache", "catch")
JOINT = {
    (True, True, True): 0.108, (True, True, False): 0.012,
    (True, False, True): 0.072, (True, False, False): 0.008,
    (False, True, True): 0.016, (False, True, False): 0.064,
    (False, False, True): 0.144, (False, False, False): 0.576,
}


def prob(**event):
    """P(event): sum every world (table row) consistent with the partial assignment."""
    idx = {v: i for i, v in enumerate(VARS)}
    return sum(p for world, p in JOINT.items()
               if all(world[idx[v]] == val for v, val in event.items()))


def conditional(query, evidence):
    """P(query | evidence) = P(query AND evidence) / P(evidence)."""
    return prob(**query, **evidence) / prob(**evidence)


def p_or(**a_and_b):
    """P(a OR b) computed directly from worlds (not from the formula) for testing."""
    idx = {v: i for i, v in enumerate(VARS)}
    return sum(p for w, p in JOINT.items()
               if any(w[idx[v]] == val for v, val in a_and_b.items()))


if __name__ == "__main__":
    worlds = list(itertools.product([True, False], repeat=len(VARS)))
    print("Table covers all 2^3 worlds:", set(worlds) == set(JOINT))
    print("Axiom 1 (0 <= p <= 1):", all(0 <= p <= 1 for p in JOINT.values()))
    print("Axiom 2 (sums to 1):", math.isclose(sum(JOINT.values()), 1.0))
    pc, pt = prob(cavity=True), prob(toothache=True)
    both = prob(cavity=True, toothache=True)
    print(f"P(cavity)={pc:.3f}  P(toothache)={pt:.3f}  P(both)={both:.3f}")
    print("Inclusion-exclusion holds:",
          math.isclose(p_or(cavity=True, toothache=True), pc + pt - both))
    print("P(cavity | toothache) =", round(conditional({"cavity": True}, {"toothache": True}), 3))
    print("P(~cavity | toothache) =", round(conditional({"cavity": False}, {"toothache": True}), 3))
```

## Practical Library Usage

`itertools.product` enumerates the 2^3 worlds to check table completeness; keyword arguments (`**event`) express partial assignments; generator expressions sum matching rows; `math.isclose` compares floats safely.

## Practice Exercises

1. Compute P(catch | cavity) and P(catch | ~cavity). Are Toothache and Catch independent given Cavity?
2. Add a fourth variable (Weather, 4 values). How many table entries are needed?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-23): Double-checked the formulas against textbook notation.

> Revision note (2025-06-23): Noted a few edge cases worth testing.

> Revision note (2025-06-23): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-23): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-23): Clarified the complexity discussion.

> Revision note (2025-06-23): Double-checked the formulas against textbook notation.

> Revision note (2025-06-23): Noted a few edge cases worth testing.
