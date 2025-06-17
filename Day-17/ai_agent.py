"""Day 17: Knowledge-based agents - Wumpus World rules and propositional logic."""
import itertools

# Sentences: "P12" | ("not", s) | ("and", a, b) | ("or", a, b) | ("implies", a, b) | ("iff", a, b)


def evaluate(sentence, model):
    """Semantics: truth value of a sentence in a model (dict symbol -> bool)."""
    if isinstance(sentence, str):
        return model[sentence]
    op, *args = sentence
    vals = [evaluate(a, model) for a in args]
    if op == "not":
        return not vals[0]
    if op == "and":
        return all(vals)
    if op == "or":
        return any(vals)
    if op == "implies":
        return (not vals[0]) or vals[1]
    if op == "iff":
        return vals[0] == vals[1]
    raise ValueError(f"unknown operator {op}")


def symbols(sentence):
    if isinstance(sentence, str):
        return {sentence}
    return set().union(*(symbols(a) for a in sentence[1:]))


def to_string(s):
    if isinstance(s, str):
        return s
    op, *args = s
    if op == "not":
        return "~" + to_string(args[0])
    sym = {"and": "&", "or": "|", "implies": "=>", "iff": "<=>"}[op]
    return "(" + f" {sym} ".join(to_string(a) for a in args) + ")"


# Wumpus World knowledge after visiting [1,1] (safe, no breeze) and [2,1] (breeze)
KB = ("and",
      ("not", "P11"),
      ("iff", "B11", ("or", "P12", "P21")),
      ("iff", "B21", ("or", "P11", ("or", "P22", "P31"))),
      ("not", "B11"),
      "B21")


def models_of(kb):
    syms = sorted(symbols(kb))
    for values in itertools.product([False, True], repeat=len(syms)):
        model = dict(zip(syms, values))
        if evaluate(kb, model):
            yield model


if __name__ == "__main__":
    print("Rule:", to_string(KB[2]))
    good = list(models_of(KB))
    print("Symbols:", len(symbols(KB)), "| models of KB:", len(good))
    print("Pit at P12 in any model?", any(m["P12"] for m in good))
    print("Pit at P22 or P31 in every model?", all(m["P22"] or m["P31"] for m in good))
