"""Day 11: Adversarial search - zero-sum games and the Minimax algorithm."""

# Game tree: a dict maps each internal node to its children.
TREE = {
    "root": ["A", "B", "C"],
    "A": ["A1", "A2", "A3"],
    "B": ["B1", "B2", "B3"],
    "C": ["C1", "C2", "C3"],
}
# Leaves hold the utility for MAX (the zero-sum payoff for MIN is the negative).
UTILITY = {"A1": 3, "A2": 12, "A3": 8, "B1": 2, "B2": 4, "B3": 6,
           "C1": 14, "C2": 5, "C3": 2}

visited = 0


def is_terminal(node):
    return node in UTILITY


def minimax_value(node, maximizing):
    """Value of a node assuming both players play optimally."""
    global visited
    visited += 1
    if is_terminal(node):
        return UTILITY[node]
    values = [minimax_value(child, not maximizing) for child in TREE[node]]
    return max(values) if maximizing else min(values)


def minimax_decision(state):
    """MAX picks the child with the highest MIN-value."""
    return max(TREE[state], key=lambda child: minimax_value(child, False))


if __name__ == "__main__":
    for child in TREE["root"]:
        print(f"value of {child} (MIN to move) =", minimax_value(child, False))
    visited = 0
    move = minimax_decision("root")
    print("MAX's best move:", move, "| nodes visited:", visited)
    print("Root minimax value:", minimax_value("root", True))
