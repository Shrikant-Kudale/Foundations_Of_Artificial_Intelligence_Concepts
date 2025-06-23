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
