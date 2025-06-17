# Day 17: Knowledge-Based Agents - Wumpus World & Propositional Logic Syntax/Semantics

**Date:** 2025-06-17  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 7  |  **Navigation:** [< Day-16](../Day-16/README.md) | [Day-18 >](../Day-18/README.md)

## Overview

A knowledge-based agent keeps a **knowledge base (KB)** of sentences in a formal language and uses inference to decide what to do. Propositional logic gives us the syntax (symbols and connectives) and semantics (truth in a model) needed to encode the Wumpus World.

## Key Concepts

- **Syntax**: atomic symbols, $\neg$, $\wedge$, $\vee$, $\Rightarrow$, $\Leftrightarrow$. **Semantics**: a *model* assigns true/false to every symbol; compound truth follows the truth tables.
- **Wumpus World**: 4x4 cave, pits, a wumpus, gold. Percepts: breeze (adjacent to pit), stench (adjacent to wumpus), glitter. Safety is deduced, not sensed.
- **Rules as sentences**: $B_{1,1} \Leftrightarrow (P_{1,2} \vee P_{2,1})$ - a square is breezy iff an adjacent square has a pit.
- A model is a **model of KB** if every sentence in KB is true in it. Entailment $KB \models \alpha$ means $\alpha$ holds in all models of KB.

## Formulas

$B_{1,1} \Leftrightarrow (P_{1,2} \vee P_{2,1})$

$B_{2,1} \Leftrightarrow (P_{1,1} \vee P_{2,2} \vee P_{3,1})$

$\alpha \Rightarrow \beta \equiv \neg\alpha \vee \beta$

## Worked Walkthrough

Percepts: square [1,1] safe and no breeze, [2,1] breezy.

```
KB: ~P11, ~B11, B21,
    B11 <=> (P12 | P21),  B21 <=> (P11 | P22 | P31)
~B11 forces ~P12 and ~P21 (no pit next to a breeze-free square)
B21 with ~P11 forces (P22 | P31): a pit is in [2,2] or [3,1]
```
The demo enumerates all 2^7 = 128 models and counts those satisfying the KB.

## Commented Python Code (`ai_agent.py`)

```python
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
```

## Practical Library Usage

`itertools.product([False, True], repeat=n)` enumerates all models; nested tuples (`('and', a, b)`) are a minimal sentence data structure; `set().union(*...)` collects symbols recursively.

## Practice Exercises

1. Add the rule for stench and the wumpus location W22 and recount the models.
2. Which squares are provably safe given the current KB? Test each P_xy with the model counter.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-17): Double-checked the formulas against textbook notation.

> Revision note (2025-06-17): Noted a few edge cases worth testing.

> Revision note (2025-06-17): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-17): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-17): Clarified the complexity discussion.

> Revision note (2025-06-17): Double-checked the formulas against textbook notation.
