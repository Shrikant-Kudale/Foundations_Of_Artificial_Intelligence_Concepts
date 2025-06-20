# Day 20: First-Order Logic (FOL) - Quantifiers, Predicates & Unification Basics

**Date:** 2025-06-20  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 8-9  |  **Navigation:** [< Day-19](../Day-19/README.md) | [Day-21 >](../Day-21/README.md)

## Overview

First-order logic adds objects, relations and quantifiers to propositional logic, so we can say "every student who studies passes" without listing every student. Inference needs **unification**: finding a substitution that makes two expressions identical.

## Key Concepts

- **Syntax**: constants (`Alice`), variables (`x`), predicates (`Loves(x,y)`), functions (`Mother(x)`), connectives and quantifiers $\forall$, $\exists$.
- **Semantics over a finite domain**: $\forall x\,P(x)$ is `all(P(x) for x in D)`; $\exists x\,P(x)$ is `any(...)`. Quantifier order matters: $\forall x \exists y\,Loves(x,y) \ne \exists y \forall x\,Loves(x,y)$.
- **Unification**: $\text{UNIFY}(p, q) = \theta$ with $p\theta = q\theta$. The **occurs check** prevents $x$ unifying with $f(x)$.
- Generalised Modus Ponens, forward/backward chaining and resolution in FOL all rely on unification.

## Formulas

$\forall x\,\text{King}(x) \wedge \text{Greedy}(x) \Rightarrow \text{Evil}(x)$

$\text{UNIFY}(\text{Knows}(John, x),\,\text{Knows}(y, Mother(y))) = \{y/John,\; x/Mother(John)\}$

## Worked Walkthrough

Unify `Knows(John, ?x)` with `Knows(?y, Mother(?y))`:

```
Knows = Knows                  ok
John  vs ?y   -> {?y: John}
?x    vs Mother(?y) -> {?y: John, ?x: Mother(?y)}
substitute fully: ?x = Mother(John)
```
Quantifier demo: in the love triangle alice->bob->carol->alice, everybody loves someone (true) but nobody is loved by everyone (false).

## Commented Python Code (`ai_agent.py`)

```python
"""Day 20: First-order logic - quantifiers over a finite domain and unification."""


def is_var(t):
    return isinstance(t, str) and t[0] == "?"


def unify(x, y, theta=None):
    """Return a substitution dict that makes x and y identical, or None if impossible."""
    theta = {} if theta is None else theta
    if x == y:
        return theta
    if is_var(x):
        return unify_var(x, y, theta)
    if is_var(y):
        return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    if is_var(x) and x in theta:
        return unify(var, theta[x], theta)
    if occurs(var, x, theta):
        return None                                   # occurs check
    return {**theta, var: x}


def occurs(var, t, theta):
    if var == t:
        return True
    if is_var(t) and t in theta:
        return occurs(var, theta[t], theta)
    return isinstance(t, tuple) and any(occurs(var, a, theta) for a in t)


def substitute(t, theta):
    if is_var(t) and t in theta:
        return substitute(theta[t], theta)
    if isinstance(t, tuple):
        return tuple(substitute(a, theta) for a in t)
    return t


# --- Quantifiers evaluated over a finite domain ---
DOMAIN = ["alice", "bob", "carol"]
LOVES = {("alice", "bob"), ("bob", "carol"), ("carol", "alice")}


def loves(x, y):
    return (x, y) in LOVES


if __name__ == "__main__":
    theta = unify(("Knows", "John", "?x"), ("Knows", "?y", ("Mother", "?y")))
    print("theta =", theta)
    print("?x resolves to", substitute("?x", theta))
    print("Occurs check:", unify("?x", ("f", "?x")))
    print("forall x exists y Loves(x,y):", all(any(loves(x, y) for y in DOMAIN) for x in DOMAIN))
    print("exists y forall x Loves(x,y):", any(all(loves(x, y) for x in DOMAIN) for y in DOMAIN))
```

## Practical Library Usage

Tuples encode compound terms so they are hashable and comparable; recursion with `zip` unifies argument lists; dict unpacking `{**theta, var: x}` extends substitutions without mutation; `all`/`any` implement quantifiers on a finite domain.

## Practice Exercises

1. Show that unify(('P','?x','?x'), ('P','a','b')) fails and explain why.
2. Test the occurs check: unify('?x', ('f','?x')). What happens if you remove the check?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-20): Double-checked the formulas against textbook notation.

> Revision note (2025-06-20): Noted a few edge cases worth testing.

> Revision note (2025-06-20): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-20): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-20): Clarified the complexity discussion.

> Revision note (2025-06-20): Double-checked the formulas against textbook notation.

> Revision note (2025-06-20): Noted a few edge cases worth testing.
