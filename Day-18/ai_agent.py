"""Day 18: Propositional inference - truth tables, Modus Ponens and Resolution."""
import itertools


def evaluate(s, model):
    if isinstance(s, str):
        return model[s]
    op, *args = s
    v = [evaluate(a, model) for a in args]
    return {"not": lambda: not v[0], "and": lambda: all(v), "or": lambda: any(v),
            "implies": lambda: (not v[0]) or v[1]}[op]()


def symbols(s):
    return {s} if isinstance(s, str) else set().union(*(symbols(a) for a in s[1:]))


def tt_entails(kb, alpha):
    """Model checking: alpha must be true in every model where kb is true."""
    syms = sorted(symbols(kb) | symbols(alpha))
    for values in itertools.product([False, True], repeat=len(syms)):
        model = dict(zip(syms, values))
        if evaluate(kb, model) and not evaluate(alpha, model):
            return False
    return True


def modus_ponens(facts, implications):
    """Repeatedly apply: from p and (p => q) infer q."""
    known = set(facts)
    changed = True
    while changed:
        changed = False
        for premise, conclusion in implications:
            if premise in known and conclusion not in known:
                known.add(conclusion)
                changed = True
    return known


def negate(lit):
    return lit[1:] if lit.startswith("~") else "~" + lit


def resolve(c1, c2):
    """All resolvents of two clauses (frozensets of literals)."""
    return [frozenset((c1 - {lit}) | (c2 - {negate(lit)}))
            for lit in c1 if negate(lit) in c2]


def pl_resolution(clauses, query_literal):
    """Refutation: add ~query, resolve until the empty clause appears (entailed)."""
    clauses = set(clauses) | {frozenset([negate(query_literal)])}
    while True:
        new = set()
        for c1, c2 in itertools.combinations(clauses, 2):
            for r in resolve(c1, c2):
                if not r:
                    return True                       # empty clause derived
                new.add(r)
        if new <= clauses:
            return False                              # nothing new: not entailed
        clauses |= new


if __name__ == "__main__":
    kb = ("and", ("implies", "P", "Q"), ("and", ("implies", "Q", "R"), "P"))
    print("Truth table: KB |= R ?", tt_entails(kb, "R"))
    print("Truth table: KB |= ~P ?", tt_entails(kb, ("not", "P")))
    print("Modus Ponens closure:", sorted(modus_ponens({"P"}, [("P", "Q"), ("Q", "R")])))
    cnf = [frozenset({"~P", "Q"}), frozenset({"~Q", "R"}), frozenset({"P"})]
    print("Resolution: KB |= R ?", pl_resolution(cnf, "R"))
