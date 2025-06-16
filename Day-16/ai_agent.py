"""Day 16: Constraint propagation - Forward Checking and AC-3 arc consistency."""
import copy
from collections import deque

NEIGHBORS = {
    "WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"], "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": [],
}
COLORS = ["red", "green", "blue"]


def revise(domains, xi, xj):
    """Delete values of xi with no supporting value in xj (constraint: xi != xj)."""
    removed = False
    for x in list(domains[xi]):
        if not any(x != y for y in domains[xj]):
            domains[xi].remove(x)
            removed = True
    return removed


def ac3(domains):
    """Enforce arc consistency; returns False if some domain becomes empty."""
    queue = deque((xi, xj) for xi in NEIGHBORS for xj in NEIGHBORS[xi])
    while queue:
        xi, xj = queue.popleft()
        if revise(domains, xi, xj):
            if not domains[xi]:
                return False
            for xk in NEIGHBORS[xi]:
                if xk != xj:
                    queue.append((xk, xi))            # xi changed: recheck its neighbours
    return True


def forward_check(domains, var, value):
    """Assign var=value and prune it from every neighbour's domain."""
    new = copy.deepcopy(domains)
    new[var] = [value]
    for n in NEIGHBORS[var]:
        if value in new[n]:
            new[n].remove(value)
        if not new[n]:
            return None                               # wipe-out: backtrack immediately
    return new


def solve(domains, assignment=None):
    assignment = {} if assignment is None else assignment
    if len(assignment) == len(NEIGHBORS):
        return dict(assignment)
    var = min((v for v in NEIGHBORS if v not in assignment), key=lambda v: len(domains[v]))
    for value in domains[var]:
        new = forward_check(domains, var, value)
        if new is not None:
            assignment[var] = value
            result = solve(new, assignment)
            if result:
                return result
            del assignment[var]
    return None


if __name__ == "__main__":
    domains = {v: list(COLORS) for v in NEIGHBORS}
    domains["WA"] = ["red"]                           # a pre-assigned value
    print("AC-3 consistent:", ac3(domains))
    print("Domains after AC-3:", domains)
    print("Solution:", solve(domains))
