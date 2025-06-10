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
