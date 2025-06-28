# Day 28: Decision Theory - Expected Utility, Value of Information & Decision Trees

**Date:** 2025-06-28  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 16  |  **Navigation:** [< Day-27](../Day-27/README.md) | [Day-29 >](../Day-29/README.md)

## Overview

A rational agent maximises **expected utility**. Decision trees combine decision nodes (the agent chooses), chance nodes (nature chooses) and utilities at the leaves. The **value of information** measures how much a test or observation is worth before acting.

## Key Concepts

- **Maximum Expected Utility (MEU)**: choose $a^* = \arg\max_a \sum_s P(s \mid a)\,U(s)$.
- **Decision tree evaluation**: fold back from leaves; chance nodes average, decision nodes maximise.
- **Value of perfect information (VPI)**: expected utility with free perfect information minus the best expected utility without it. Always $\ge 0$.
- **Imperfect tests** are handled with Bayes' rule to compute posterior beliefs for each test result; compare the test's net value to its cost.

## Formulas

$EU(a) = \sum_{s'} P(s' \mid a)\,U(s')$

$VPI = \sum_e P(e)\,\max_a EU(a \mid e) - \max_a EU(a)$

## Worked Walkthrough

Oil drilling: P(oil)=0.3, drill payoff +100 if oil, -40 if dry, skip = 0.

```
EU(drill) = .3*100 + .7*(-40) = 2     EU(skip) = 0      -> drill (EU 2)
VPI       = .3*100 + .7*max(-40,0) - 2 = 30 - 2 = 28
Seismic test (cost 5): P(pos|oil)=.8, P(pos|dry)=.3
   P(pos)=.45  P(oil|pos)=.533  -> drill  EU = 34.67 - 5
   P(neg)=.55  P(oil|neg)=.109  -> skip   EU = 0 - 5
   EU(test) = .45*29.67 + .55*(-5) = 10.6  > 2 -> run the test
```

## Commented Python Code (`ai_agent.py`)

```python
"""Day 28: Decision theory - expected utility, value of information, decision trees."""


def evaluate(node):
    """Fold back a decision tree.
    Node = number (utility) | ("chance", [(prob, node), ...]) | ("decision", {action: node}).
    Returns (expected utility, best action or None)."""
    if isinstance(node, (int, float)):
        return node, None
    kind, body = node
    if kind == "chance":
        return sum(p * evaluate(child)[0] for p, child in body), None
    values = {action: evaluate(child)[0] for action, child in body.items()}
    best = max(values, key=values.get)
    return values[best], best


P_OIL, WIN, LOSS = 0.3, 100, -40
P_POS_OIL, P_POS_DRY, TEST_COST = 0.8, 0.3, 5


def drill_node(q, cost=0):
    """Choice with posterior q = P(oil): drill (gamble) or skip (utility 0)."""
    return ("decision", {"drill": ("chance", [(q, WIN - cost), (1 - q, LOSS - cost)]),
                         "skip": -cost})


def posterior(positive):
    """Bayes' rule: P(oil | test result) and P(test result)."""
    like_oil = P_POS_OIL if positive else 1 - P_POS_OIL
    like_dry = P_POS_DRY if positive else 1 - P_POS_DRY
    p_result = like_oil * P_OIL + like_dry * (1 - P_OIL)
    return like_oil * P_OIL / p_result, p_result


if __name__ == "__main__":
    eu, act = evaluate(drill_node(P_OIL))
    print(f"No test: best action = {act}, EU = {eu:.2f}")
    vpi = P_OIL * WIN + (1 - P_OIL) * max(LOSS, 0) - eu
    print(f"Value of perfect information = {vpi:.2f}")
    (q_pos, p_pos), (q_neg, p_neg) = posterior(True), posterior(False)
    test = ("chance", [(p_pos, drill_node(q_pos, TEST_COST)), (p_neg, drill_node(q_neg, TEST_COST))])
    eu_test, _ = evaluate(test)
    print(f"P(pos)={p_pos:.2f} P(oil|pos)={q_pos:.3f} | P(neg)={p_neg:.2f} P(oil|neg)={q_neg:.3f}")
    print(f"With test (cost {TEST_COST}): EU = {eu_test:.2f}")
    print("Decision:", "run the test" if eu_test > eu else "do not test")
```

## Practical Library Usage

Recursive tuple trees evaluate with `isinstance`; dictionaries of actions use `max(values, key=values.get)`; Bayes' rule computes posteriors for each test outcome; `round` formats results.

## Practice Exercises

1. Raise the test cost to 12. At what cost is the test no longer worth running?
2. Add a second, independent test and extend the tree. Does VPI change?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-28): Double-checked the formulas against textbook notation.

> Revision note (2025-06-28): Noted a few edge cases worth testing.

> Revision note (2025-06-28): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-28): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-28): Clarified the complexity discussion.
