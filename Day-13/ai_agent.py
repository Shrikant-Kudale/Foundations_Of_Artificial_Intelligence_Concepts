"""Day 13: Expectiminimax for stochastic games and a Monte Carlo (UCB1) move chooser."""
import math
import random


# ---- Expectiminimax: a node is a number (utility) or a (kind, children) tuple ----
def expectiminimax(node):
    if isinstance(node, (int, float)):
        return node
    kind, children = node
    if kind == "max":
        return max(expectiminimax(c) for c in children)
    if kind == "min":
        return min(expectiminimax(c) for c in children)
    # chance node: children are (probability, subtree) pairs -> weighted average
    return sum(p * expectiminimax(c) for p, c in children)


GAME = ("max", [
    ("chance", [(0.5, ("min", [3, 5])), (0.5, ("min", [-2, 8]))]),
    ("chance", [(0.5, ("min", [4, 4])), (0.5, ("min", [1, 9]))]),
])


# ---- Monte Carlo move choice for Nim (take 1-3 stones, taking the last stone wins) ----
def playout(pile, to_move):
    """Random play-out from a position with `pile` stones; returns the winning player."""
    while True:
        pile -= random.randint(1, min(3, pile))
        if pile == 0:
            return to_move
        to_move = 1 - to_move


def mcts_move(pile, simulations=2000, c=1.4):
    """Treat each legal root move as a bandit arm and pick arms with UCB1."""
    moves = [m for m in (1, 2, 3) if m <= pile]
    wins = {m: 0 for m in moves}
    plays = {m: 0 for m in moves}
    for n in range(1, simulations + 1):
        def ucb(m):
            if plays[m] == 0:
                return math.inf                  # try every move at least once
            return wins[m] / plays[m] + c * math.sqrt(math.log(n) / plays[m])
        m = max(moves, key=ucb)
        left = pile - m
        winner = 0 if left == 0 else playout(left, 1)   # player 0 = us, 1 = opponent
        plays[m] += 1
        wins[m] += (winner == 0)
    return max(moves, key=lambda m: plays[m]), plays


if __name__ == "__main__":
    random.seed(5)
    print("Expectiminimax value:", expectiminimax(GAME))
    best, visits = mcts_move(10)
    print("MCTS best move for pile=10:", best, "| visit counts:", visits)
    print("Theory: take", 10 % 4, "to leave a multiple of 4")
