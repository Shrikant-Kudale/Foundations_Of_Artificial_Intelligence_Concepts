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
