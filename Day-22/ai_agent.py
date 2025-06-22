"""Day 22: Means-ends analysis and extracting a partial-order plan."""
# name: (preconditions, add effects, delete effects)
ACTIONS = {
    "get_bread": ((), {"bread"}, set()),
    "toast_bread": (("bread",), {"toast"}, {"bread"}),
    "boil_water": ((), {"hot_water"}, set()),
    "get_cup": ((), {"cup"}, set()),
    "make_tea": (("hot_water", "cup"), {"tea"}, {"hot_water"}),
    "serve": (("toast", "tea"), {"served"}, set()),
}


def achieve(fact, state, plan):
    """Means-ends analysis: reduce the difference 'fact is missing' by choosing an
    action that adds it, then recursively achieving that action's preconditions."""
    if fact in state:
        return state
    for name, (pre, add, dele) in ACTIONS.items():
        if fact in add:
            for p in pre:
                state = achieve(p, state, plan)
            plan.append(name)
            return (state - dele) | add
    raise ValueError(f"no action achieves {fact}")


def partial_order(plan):
    """Edges i -> j: j consumes a fact made by i (causal link), or j deletes a
    precondition of an earlier step i (that step must stay before the deleter)."""
    edges = set()
    for j, name in enumerate(plan):
        pre, _, dele = ACTIONS[name]
        for p in pre:
            producers = [i for i in range(j) if p in ACTIONS[plan[i]][1]]
            if producers:
                edges.add((producers[-1], j))
        for i in range(j):
            if set(ACTIONS[plan[i]][0]) & dele:
                edges.add((i, j))
    return edges


def layers(plan, edges):
    """Longest-path levels: steps on the same level are unordered (parallelisable)."""
    level = {}
    for j in range(len(plan)):
        level[j] = 1 + max((level[i] for i, k in edges if k == j), default=-1)
    groups = {}
    for j, lv in level.items():
        groups.setdefault(lv, []).append(plan[j])
    return [groups[k] for k in sorted(groups)]


if __name__ == "__main__":
    steps = []
    achieve("served", frozenset(), steps)
    print("Total-order plan:", steps)
    edges = partial_order(steps)
    print("Ordering constraints:", sorted((steps[i], steps[j]) for i, j in edges))
    for n, group in enumerate(layers(steps, edges)):
        print(f"Layer {n}: {group}")
