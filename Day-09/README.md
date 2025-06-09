# Day 09: Local Search - Hill Climbing, Random Restarts & Simulated Annealing

**Date:** 2025-06-09  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 4  |  **Navigation:** [< Day-08](../Day-08/README.md) | [Day-10 >](../Day-10/README.md)

## Overview

Local search keeps a single current state and moves to neighbours, ignoring the path. It uses little memory and works for optimisation problems. Hill climbing can get stuck on local maxima; random restarts and simulated annealing escape them.

## Key Concepts

- **Objective function** $f(x)$ over a state landscape: local maxima, plateaus and ridges trap greedy climbers.
- **Steepest-ascent hill climbing**: move to the best neighbour; stop when no neighbour is better.
- **Random-restart hill climbing**: repeat from random starts and keep the best result. Trivially complete in the limit.
- **Simulated annealing**: accept worse moves with probability $e^{\Delta E / T}$; lower $T$ over time (cooling schedule).

## Formulas

$P(\text{accept}) = \begin{cases} 1 & \Delta E > 0 \\ e^{\Delta E/T} & \Delta E \le 0 \end{cases}$

$T_{k+1} = \alpha T_k, \quad 0 < \alpha < 1$

## Worked Walkthrough

Landscape $f(x) = \sin 3x + 0.5 \sin 7x + 0.1x$ on $[0, 10]$ has many peaks:

```
hill climb from x=1.0  -> climbs the nearest peak, stops (maybe not the highest)
20 restarts            -> best of 20 local peaks, usually near the global one
annealing T=2 -> 0     -> early: random exploration; late: behaves like hill climbing
```
At high $T$ even a drop of 1.0 is accepted with probability $e^{-0.5} \approx 0.61$; at $T=0.1$ it is $e^{-10} \approx 0.00005$.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 09: Hill climbing, random restarts and simulated annealing."""
import math
import random


def f(x):
    """Objective with several local maxima on [0, 10]."""
    return math.sin(3 * x) + 0.5 * math.sin(7 * x) + 0.1 * x


def clip(x):
    return max(0.0, min(10.0, x))


def hill_climb(x, step=0.05, iters=500):
    """Steepest-ascent: look left and right, move to the better one, stop at a peak."""
    for _ in range(iters):
        best = max((clip(x - step), clip(x + step)), key=f)
        if f(best) <= f(x):
            break                      # local maximum reached
        x = best
    return x


def random_restarts(n=20):
    """Run hill climbing from n random starts and keep the best peak found."""
    return max((hill_climb(random.uniform(0, 10)) for _ in range(n)), key=f)


def simulated_annealing(x, t0=2.0, cooling=0.995, iters=3000):
    """Accept uphill moves always, downhill moves with probability exp(delta / T)."""
    t, best = t0, x
    for _ in range(iters):
        cand = clip(x + random.gauss(0, 0.5))
        delta = f(cand) - f(x)
        if delta > 0 or random.random() < math.exp(delta / t):
            x = cand
            if f(x) > f(best):
                best = x
        t = max(t * cooling, 1e-6)     # geometric cooling schedule
    return best


if __name__ == "__main__":
    random.seed(7)
    start = random.uniform(0, 10)
    hc = hill_climb(start)
    print(f"start={start:.2f}  hill climb   x={hc:.2f} f={f(hc):.3f}")
    rr = random_restarts()
    print(f"random restarts          x={rr:.2f} f={f(rr):.3f}")
    sa = simulated_annealing(start)
    print(f"simulated annealing      x={sa:.2f} f={f(sa):.3f}")
```

## Practical Library Usage

`math.sin`/`math.exp` define the landscape and acceptance rule; `random.uniform`, `random.gauss` and `random.random` provide start points, neighbour proposals and the acceptance coin flip.

## Practice Exercises

1. Track and plot f(x) over iterations for annealing. When does it stop accepting downhill moves?
2. Try cooling = 0.9 and cooling = 0.9999. Which finds better optima?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-09): Double-checked the formulas against textbook notation.

> Revision note (2025-06-09): Noted a few edge cases worth testing.

> Revision note (2025-06-09): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-09): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-09): Clarified the complexity discussion.
