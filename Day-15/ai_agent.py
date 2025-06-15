"""Day 15: CSP heuristics - MRV, Degree and Least Constraining Value."""
NEIGHBORS = {
    "WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"], "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": [],
}
COLORS = ["red", "green", "blue"]
calls = 0


def legal_values(var, assignment):
    used = {assignment[n] for n in NEIGHBORS[var] if n in assignment}
    return [c for c in COLORS if c not in used]


def select_variable(assignment, use_heuristics=True):
    unassigned = [v for v in NEIGHBORS if v not in assignment]
    if not use_heuristics:
        return unassigned[0]
    # MRV: fewest legal values first; ties broken by degree (most unassigned neighbours)
    return min(unassigned, key=lambda v: (
        len(legal_values(v, assignment)),
        -sum(1 for n in NEIGHBORS[v] if n not in assignment)))


def order_values(var, assignment):
    """LCV: prefer the colour that removes the fewest options from unassigned neighbours."""
    def ruled_out(color):
        return sum(1 for n in NEIGHBORS[var]
                   if n not in assignment and color in legal_values(n, assignment))
    return sorted(legal_values(var, assignment), key=ruled_out)


def solve(assignment, use_heuristics=True):
    global calls
    calls += 1
    if len(assignment) == len(NEIGHBORS):
        return dict(assignment)
    var = select_variable(assignment, use_heuristics)
    values = order_values(var, assignment) if use_heuristics else legal_values(var, assignment)
    for color in values:
        assignment[var] = color
        result = solve(assignment, use_heuristics)
        if result:
            return result
        del assignment[var]
    return None


if __name__ == "__main__":
    for label, flag in [("naive order", False), ("MRV + degree + LCV", True)]:
        calls = 0
        solution = solve({}, flag)
        print(f"{label:20s} calls={calls:3d} solution={solution}")
