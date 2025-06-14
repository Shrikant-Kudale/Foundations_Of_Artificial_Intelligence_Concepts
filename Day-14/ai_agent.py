"""Day 14: Constraint Satisfaction Problems - map coloring and N-Queens."""


class CSP:
    """Variables, domains and a binary constraint function constraint(A, a, B, b)."""
    def __init__(self, variables, domains, constraint):
        self.variables, self.domains, self.constraint = variables, domains, constraint

    def consistent(self, var, value, assignment):
        return all(self.constraint(var, value, other, val)
                   for other, val in assignment.items())


def backtrack(csp, assignment=None):
    """Depth-first search over partial assignments; undo on failure."""
    assignment = {} if assignment is None else assignment
    if len(assignment) == len(csp.variables):
        return dict(assignment)
    var = next(v for v in csp.variables if v not in assignment)
    for value in csp.domains[var]:
        if csp.consistent(var, value, assignment):
            assignment[var] = value
            result = backtrack(csp, assignment)
            if result:
                return result
            del assignment[var]                       # backtrack
    return None


# --- Map colouring (Australia) ---
BORDERS = {("WA", "NT"), ("WA", "SA"), ("NT", "SA"), ("NT", "Q"), ("SA", "Q"),
           ("SA", "NSW"), ("SA", "V"), ("Q", "NSW"), ("NSW", "V")}
REGIONS = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]


def colour_constraint(a, ca, b, cb):
    adjacent = (a, b) in BORDERS or (b, a) in BORDERS
    return not adjacent or ca != cb


# --- N-Queens: variable = column, value = row ---
def queens_constraint(c1, r1, c2, r2):
    return r1 != r2 and abs(r1 - r2) != abs(c1 - c2)


if __name__ == "__main__":
    australia = CSP(REGIONS, {r: ["red", "green", "blue"] for r in REGIONS}, colour_constraint)
    print("Map colouring:", backtrack(australia))
    n = 6
    queens = CSP(list(range(n)), {c: list(range(n)) for c in range(n)}, queens_constraint)
    solution = backtrack(queens)
    print(f"{n}-Queens rows by column:", [solution[c] for c in range(n)])
