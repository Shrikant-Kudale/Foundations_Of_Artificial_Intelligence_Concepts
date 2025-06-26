# Day 26: Exact & Approximate Inference in Bayesian Networks (Prior/Rejection Sampling)

**Date:** 2025-06-26  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 13  |  **Navigation:** [< Day-25](../Day-25/README.md) | [Day-27 >](../Day-27/README.md)

## Overview

Given evidence, we want the posterior $P(X \mid e)$. **Inference by enumeration** is exact: sum the joint over all hidden variables. **Sampling** methods approximate it by generating random worlds from the network; **rejection sampling** discards worlds that disagree with the evidence.

## Key Concepts

- **Enumeration**: $P(X \mid e) = \alpha \sum_{y} P(X, e, y)$ with the joint factorised by the network. Exponential in the number of hidden variables.
- **Prior sampling**: sample each variable in topological order from $P(X_i \mid \text{parents})$. The fraction of samples matching an event converges to its probability.
- **Rejection sampling**: keep only samples consistent with the evidence; estimate the query from the survivors. Wasteful when the evidence is unlikely.
- Estimates are consistent: error shrinks like $1/\sqrt{N_{\text{accepted}}}$.

## Formulas

$P(B \mid j, m) = \alpha \sum_{e}\sum_{a} P(B)P(e)P(a \mid B,e)P(j \mid a)P(m \mid a)$

$\hat P(B{=}b \mid e) = \dfrac{N_{\text{accepted}}(B{=}b)}{N_{\text{accepted}}}$

## Worked Walkthrough

Query: P(Burglary | JohnCalls=true, MaryCalls=true).

```
exact (enumeration):  about 0.284
rejection sampling:   P(j and m) ~= 0.002  -> only ~0.2% of samples survive
                      with 200,000 samples about 400 are kept, so expect noise (~0.28 +/- 0.03)
```
Enumeration sums 4 hidden-variable combinations per value of B; sampling trades exactness for scalability.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 26: Exact (enumeration) and approximate (rejection sampling) inference."""
import random

# Burglary network CPTs
P_B, P_E = 0.001, 0.002
P_A = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}      # P(JohnCalls | Alarm)
P_M = {True: 0.70, False: 0.01}      # P(MaryCalls | Alarm)


def bern(p):
    return random.random() < p


def joint(b, e, a, j, m):
    """Full joint = product of local conditional probabilities."""
    p = (P_B if b else 1 - P_B) * (P_E if e else 1 - P_E)
    p *= P_A[(b, e)] if a else 1 - P_A[(b, e)]
    p *= P_J[a] if j else 1 - P_J[a]
    p *= P_M[a] if m else 1 - P_M[a]
    return p


def enumeration_ask(j=True, m=True):
    """Exact P(Burglary=true | j, m): sum out the hidden variables E and A."""
    dist = {b: sum(joint(b, e, a, j, m) for e in (True, False) for a in (True, False))
            for b in (True, False)}
    return dist[True] / sum(dist.values())            # normalise


def prior_sample():
    """Sample every variable in topological order."""
    b, e = bern(P_B), bern(P_E)
    a = bern(P_A[(b, e)])
    return {"B": b, "E": e, "A": a, "J": bern(P_J[a]), "M": bern(P_M[a])}


def rejection_sampling(evidence, n=200_000):
    """Keep only samples that agree with the evidence; estimate P(B=true | evidence)."""
    counts = {True: 0, False: 0}
    for _ in range(n):
        s = prior_sample()
        if all(s[k] == v for k, v in evidence.items()):
            counts[s["B"]] += 1
    accepted = sum(counts.values())
    return (counts[True] / accepted if accepted else float("nan")), accepted


if __name__ == "__main__":
    random.seed(2024)
    print("Exact (enumeration):", round(enumeration_ask(), 4))
    estimate, accepted = rejection_sampling({"J": True, "M": True})
    print(f"Rejection sampling : {estimate:.4f} using {accepted} accepted samples")
```

## Practical Library Usage

`random.random()` draws Bernoulli samples; dictionaries store CPTs keyed by parent values; generator expressions sum the joint over hidden variables; `float('nan')` signals an empty accepted set.

## Practice Exercises

1. Run rejection sampling with 1,000 and 1,000,000 samples and compare variances.
2. Implement likelihood weighting so no samples are thrown away.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-26): Double-checked the formulas against textbook notation.

> Revision note (2025-06-26): Noted a few edge cases worth testing.

> Revision note (2025-06-26): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-26): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-26): Clarified the complexity discussion.

> Revision note (2025-06-26): Double-checked the formulas against textbook notation.

> Revision note (2025-06-26): Noted a few edge cases worth testing.
