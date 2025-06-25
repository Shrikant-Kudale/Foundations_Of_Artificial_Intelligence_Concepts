"""Day 25: Bayesian belief networks - conditional independence via d-separation."""
import itertools

# Burglary network stored as  node -> list of parents
PARENTS = {"B": [], "E": [], "A": ["B", "E"], "J": ["A"], "M": ["A"]}


def ancestors(parents, nodes):
    """The nodes plus all of their ancestors."""
    seen, stack = set(), list(nodes)
    while stack:
        n = stack.pop()
        if n not in seen:
            seen.add(n)
            stack.extend(parents[n])
    return seen


def d_separated(parents, xs, ys, zs):
    """True iff xs and ys are conditionally independent given zs (moral-graph test)."""
    keep = ancestors(parents, set(xs) | set(ys) | set(zs))
    adj = {n: set() for n in keep}
    for child in keep:
        ps = parents[child]
        for p in ps:                                  # drop edge directions
            adj[child].add(p)
            adj[p].add(child)
        for a, b in itertools.combinations(ps, 2):    # "marry" co-parents
            adj[a].add(b)
            adj[b].add(a)
    blocked = set(zs)                                 # observing Z removes those nodes
    frontier = [x for x in xs if x not in blocked]
    seen = set(frontier)
    while frontier:
        n = frontier.pop()
        if n in ys:
            return False                              # a path to Y is still open
        for m in adj[n]:
            if m not in blocked and m not in seen:
                seen.add(m)
                frontier.append(m)
    return True


if __name__ == "__main__":
    tests = [({"B"}, {"E"}, set()), ({"B"}, {"E"}, {"A"}), ({"J"}, {"M"}, {"A"}),
             ({"J"}, {"M"}, set()), ({"B"}, {"J"}, {"A"}), ({"B"}, {"E"}, {"J"})]
    for xs, ys, zs in tests:
        verdict = d_separated(PARENTS, xs, ys, zs)
        print(f"{sorted(xs)} _|_ {sorted(ys)} | {sorted(zs)} : {verdict}")
