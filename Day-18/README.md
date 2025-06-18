# Day 18: Propositional Inference - Truth Table Enumeration, Modus Ponens & Resolution

**Date:** 2025-06-18  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 7  |  **Navigation:** [< Day-17](../Day-17/README.md) | [Day-19 >](../Day-19/README.md)

## Overview

Inference decides whether $KB \models \alpha$. Today: model checking by truth-table enumeration (sound and complete, $O(2^n)$), the Modus Ponens inference rule, and resolution refutation on clauses in conjunctive normal form (CNF).

## Key Concepts

- **Truth-table entailment (TT-ENTAILS?)**: check $\alpha$ in every model where KB is true.
- **Modus Ponens**: from $\alpha \Rightarrow \beta$ and $\alpha$ infer $\beta$. Sound, and complete for Horn clauses.
- **Resolution**: from $(\ell \vee A)$ and $(\neg \ell \vee B)$ infer $(A \vee B)$. Proving $KB \models \alpha$ by showing $KB \wedge \neg\alpha$ derives the empty clause.
- **CNF**: conjunction of clauses (disjunctions of literals). Every propositional sentence has an equivalent CNF.

## Formulas

$KB \models \alpha \iff (KB \wedge \neg\alpha) \text{ is unsatisfiable}$

$\dfrac{\ell \vee A,\;\; \neg\ell \vee B}{A \vee B}$

## Worked Walkthrough

Example KB: $P \Rightarrow Q$, $Q \Rightarrow R$, $P$. Query: $R$.

```
CNF clauses:  {~P,Q}  {~Q,R}  {P}   plus negated query {~R}
resolve {P}     with {~P,Q}  -> {Q}
resolve {Q}     with {~Q,R}  -> {R}
resolve {R}     with {~R}    -> {}   (empty clause) => KB entails R
```
Truth-table enumeration reaches the same conclusion but examines all 8 models of P, Q, R.

## Commented Python Code (`ai_agent.py`)

```python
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
```

## Practical Library Usage

`itertools.product` enumerates models; `itertools.combinations` generates clause pairs for resolution; `frozenset` makes clauses hashable so they can live in sets.

## Practice Exercises

1. Use resolution to prove the Wumpus conclusion ~P12 from the Day-17 KB (convert to CNF first).
2. Show the truth table method scales poorly: time it for n = 10, 15, 20 symbols.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-18): Double-checked the formulas against textbook notation.

> Revision note (2025-06-18): Noted a few edge cases worth testing.

> Revision note (2025-06-18): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-18): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-18): Clarified the complexity discussion.

> Revision note (2025-06-18): Double-checked the formulas against textbook notation.

> Revision note (2025-06-18): Noted a few edge cases worth testing.
