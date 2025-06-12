"""Day 12: Alpha-Beta pruning - cutting the effective branching factor to ~sqrt(b)."""
import math
import random


def make_tree(depth, branching):
    """Random game tree as nested lists with integer leaves."""
    if depth == 0:
        return random.randint(-20, 20)
    return [make_tree(depth - 1, branching) for _ in range(branching)]


def minimax(node, maximizing, counter):
    counter[0] += 1                                   # count visited nodes
    if isinstance(node, int):
        return node
    values = [minimax(child, not maximizing, counter) for child in node]
    return max(values) if maximizing else min(values)


def alphabeta(node, maximizing, alpha, beta, counter):
    """alpha = best value MAX can guarantee, beta = best value MIN can guarantee."""
    counter[0] += 1
    if isinstance(node, int):
        return node
    if maximizing:
        value = -math.inf
        for child in node:
            value = max(value, alphabeta(child, False, alpha, beta, counter))
            alpha = max(alpha, value)
            if alpha >= beta:
                break                                 # beta cutoff: MIN will avoid this node
        return value
    value = math.inf
    for child in node:
        value = min(value, alphabeta(child, True, alpha, beta, counter))
        beta = min(beta, value)
        if alpha >= beta:
            break                                     # alpha cutoff: MAX will avoid this node
    return value


if __name__ == "__main__":
    random.seed(42)
    depth, branching = 6, 3
    tree = make_tree(depth, branching)
    mm_count, ab_count = [0], [0]
    mm_value = minimax(tree, True, mm_count)
    ab_value = alphabeta(tree, True, -math.inf, math.inf, ab_count)
    print("Minimax value   :", mm_value, "| nodes:", mm_count[0])
    print("Alpha-beta value:", ab_value, "| nodes:", ab_count[0])
    print("Values equal    :", mm_value == ab_value)
    print("Best-case leaves ~ b^(d/2) =", round(branching ** (depth / 2)))
