# Day 10: Local Beam Search & Intro to Genetic Algorithms in State Space

**Date:** 2025-06-10  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 4  |  **Navigation:** [< Day-09](../Day-09/README.md) | [Day-11 >](../Day-11/README.md)

## Overview

Local beam search keeps $k$ states instead of one and shares information between them. Genetic algorithms add selection, crossover and mutation over a population. Both are applied to 8-queens.

## Key Concepts

- **Local beam search**: generate successors of all $k$ states, keep the $k$ best *overall*. Differs from $k$ parallel hill climbers because good states recruit more successors.
- **Stochastic beam search** samples successors in proportion to fitness to keep diversity.
- **Genetic algorithm**: population of individuals; **selection** (fitness-proportional), **crossover** (recombine two parents), **mutation** (random change).
- **8-queens fitness**: number of non-attacking pairs (maximum 28).

## Formulas

$\text{fitness}(s) = \binom{8}{2} - \#\text{attacking pairs} = 28 - \text{attacks}$

$P(\text{select } s) = \dfrac{\text{fitness}(s)}{\sum_j \text{fitness}(s_j)}$

## Worked Walkthrough

State = tuple of 8 row indices, one per column:

```
parents  a = (1,5,7,2,0,3,6,4)   b = (3,0,6,1,7,5,2,4)
cut at 3 child = a[:3] + b[3:] = (1,5,7,1,7,5,2,4)   <- one-point crossover
mutate   child[i] = random row                        <- small chance
```
Beam search with k=8 considers all 8 x 56 = 448 neighbour states each round and keeps the 8 fittest.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 10: Local beam search and a small genetic algorithm on 8-queens."""
import random

N = 8
MAX_FITNESS = N * (N - 1) // 2          # 28 non-attacking pairs = solved


def fitness(state):
    """state[i] is the row of the queen in column i; count NON-attacking pairs."""
    attacks = sum(1 for i in range(N) for j in range(i + 1, N)
                  if state[i] == state[j] or abs(state[i] - state[j]) == j - i)
    return MAX_FITNESS - attacks


def random_state():
    return tuple(random.randrange(N) for _ in range(N))


def neighbors(state):
    """Move one queen to a different row inside its own column."""
    return [state[:c] + (r,) + state[c + 1:]
            for c in range(N) for r in range(N) if r != state[c]]


def local_beam(k=8, iters=100):
    beam = [random_state() for _ in range(k)]
    for _ in range(iters):
        best = max(beam, key=fitness)
        if fitness(best) == MAX_FITNESS:
            return best
        pool = {s for b in beam for s in neighbors(b)}       # successors of ALL beam states
        beam = sorted(pool, key=fitness, reverse=True)[:k]   # keep the k best overall
    return max(beam, key=fitness)


def genetic(pop_size=60, generations=300, p_mut=0.1):
    pop = [random_state() for _ in range(pop_size)]
    for _ in range(generations):
        best = max(pop, key=fitness)
        if fitness(best) == MAX_FITNESS:
            return best
        weights = [fitness(s) + 1 for s in pop]              # +1 avoids all-zero weights
        nxt = []
        for _ in range(pop_size):
            a, b = random.choices(pop, weights=weights, k=2)  # fitness-proportional selection
            cut = random.randrange(1, N)
            child = a[:cut] + b[cut:]                         # one-point crossover
            if random.random() < p_mut:                       # mutation
                i = random.randrange(N)
                child = child[:i] + (random.randrange(N),) + child[i + 1:]
            nxt.append(child)
        pop = nxt
    return max(pop, key=fitness)


if __name__ == "__main__":
    random.seed(11)
    for name, solver in [("local beam", local_beam), ("genetic", genetic)]:
        s = solver()
        print(f"{name:10s} state={s} fitness={fitness(s)}/{MAX_FITNESS}")
```

## Practical Library Usage

`random.choices(..., weights=...)` implements fitness-proportional selection; set comprehensions deduplicate beam successors; tuple slicing builds neighbours and children immutably.

## Practice Exercises

1. Add elitism (always keep the best individual) to the genetic algorithm. Does convergence speed change?
2. Replace the beam's top-k with fitness-weighted sampling (stochastic beam search).

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-10): Double-checked the formulas against textbook notation.

> Revision note (2025-06-10): Noted a few edge cases worth testing.

> Revision note (2025-06-10): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-10): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-10): Clarified the complexity discussion.

> Revision note (2025-06-10): Double-checked the formulas against textbook notation.
