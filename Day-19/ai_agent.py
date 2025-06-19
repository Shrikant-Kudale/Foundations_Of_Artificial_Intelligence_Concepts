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
