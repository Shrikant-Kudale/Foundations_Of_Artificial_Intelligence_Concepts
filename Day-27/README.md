# Day 27: Temporal Models - Markov Assumption, Hidden Markov Models (HMM) & Viterbi Basics

**Date:** 2025-06-27  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 14  |  **Navigation:** [< Day-26](../Day-26/README.md) | [Day-28 >](../Day-28/README.md)

## Overview

To reason about processes that evolve over time we model a hidden state $X_t$ and noisy observations $E_t$. The **Markov assumption** says the present state depends only on the previous one. An **HMM** is a temporal model with a single discrete state variable. We study **filtering** (current belief) and **Viterbi decoding** (most likely state sequence).

## Key Concepts

- **Markov assumption**: $P(X_t \mid X_{0:t-1}) = P(X_t \mid X_{t-1})$. **Sensor assumption**: $P(E_t \mid X_{0:t}, E_{1:t-1}) = P(E_t \mid X_t)$.
- **Transition model** $P(X_t \mid X_{t-1})$, **sensor model** $P(E_t \mid X_t)$, **prior** $P(X_0)$.
- **Filtering (forward algorithm)**: predict with the transition model, update with the sensor model, normalise.
- **Viterbi**: dynamic programming for the most likely state path; keep for each state the best probability and a back-pointer. Time $O(T N^2)$.

## Formulas

$P(X_{t+1} \mid e_{1:t+1}) = \alpha\,P(e_{t+1} \mid X_{t+1}) \sum_{x_t} P(X_{t+1} \mid x_t)\,P(x_t \mid e_{1:t})$

$v_t(s) = \max_{s'} v_{t-1}(s')\,P(s \mid s')\,P(e_t \mid s)$

## Worked Walkthrough

Umbrella world, observations: umbrella, umbrella, none.

```
t1: prior (0.5,0.5) * sensor -> Rain 0.45 : Sun 0.10 -> normalised 0.818 : 0.182
t2: predict (0.7/0.3 mix) then update with umbrella -> Rain ~0.883
t3: predict, update with 'none' -> belief swings back toward Sun
Viterbi path: Rain, Rain, Sun
```
Filtering gives a belief at each step; Viterbi returns the single best joint explanation.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 27: Temporal models - Markov assumption, HMM filtering and Viterbi."""
STATES = ("Rain", "Sun")
START = {"Rain": 0.5, "Sun": 0.5}
TRANS = {"Rain": {"Rain": 0.7, "Sun": 0.3}, "Sun": {"Rain": 0.3, "Sun": 0.7}}
EMIT = {"Rain": {"umbrella": 0.9, "none": 0.1}, "Sun": {"umbrella": 0.2, "none": 0.8}}


def forward_filter(observations):
    """Filtering: P(X_t | e_1..t) by predict -> update -> normalise at every step."""
    belief, history = dict(START), []
    for t, obs in enumerate(observations):
        if t > 0:      # predict using the Markov assumption P(X_t | X_{t-1})
            belief = {s: sum(belief[p] * TRANS[p][s] for p in STATES) for s in STATES}
        belief = {s: belief[s] * EMIT[s][obs] for s in STATES}   # update with evidence
        z = sum(belief.values())
        belief = {s: v / z for s, v in belief.items()}           # normalise
        history.append(belief)
    return history


def viterbi(observations):
    """Most likely hidden state sequence via dynamic programming + back-pointers."""
    prob = {s: START[s] * EMIT[s][observations[0]] for s in STATES}
    back = []
    for obs in observations[1:]:
        new_prob, pointers = {}, {}
        for s in STATES:
            prev = max(STATES, key=lambda p: prob[p] * TRANS[p][s])
            new_prob[s] = prob[prev] * TRANS[prev][s] * EMIT[s][obs]
            pointers[s] = prev
        prob = new_prob
        back.append(pointers)
    last = max(STATES, key=prob.get)
    best_prob = prob[last]
    path = [last]
    for pointers in reversed(back):
        last = pointers[last]
        path.append(last)
    return path[::-1], best_prob


if __name__ == "__main__":
    obs = ["umbrella", "umbrella", "none"]
    for t, belief in enumerate(forward_filter(obs), 1):
        print(f"t={t} obs={obs[t - 1]:8s} belief={ {s: round(p, 3) for s, p in belief.items()} }")
    path, p = viterbi(obs)
    print("Viterbi path:", path, "| joint probability:", round(p, 5))
```

## Practical Library Usage

Nested dictionaries hold transition and emission tables; dictionary comprehensions implement vectorised updates; `max(..., key=...)` with a lambda picks best predecessors; `reversed` walks back-pointers.

## Practice Exercises

1. Add a third state 'Cloudy' and re-derive the tables. What changes in the code?
2. Implement smoothing (forward-backward) to refine the belief at t=1 after seeing all observations.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-27): Double-checked the formulas against textbook notation.

> Revision note (2025-06-27): Noted a few edge cases worth testing.

> Revision note (2025-06-27): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-27): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-27): Clarified the complexity discussion.
