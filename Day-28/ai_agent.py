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
