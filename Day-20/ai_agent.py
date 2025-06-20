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
