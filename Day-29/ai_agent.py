"""Day 29: Reinforcement learning intuition - gridworld MDP and value iteration."""
WALL, GAMMA, REWARD = (1, 1), 0.99, -0.04
TERMINALS = {(3, 2): 1.0, (3, 1): -1.0}
STATES = [(x, y) for x in range(4) for y in range(3) if (x, y) != WALL]
MOVES = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}
LEFT = {"U": "L", "L": "D", "D": "R", "R": "U"}        # 90-degree turn to the left
RIGHT = {v: k for k, v in LEFT.items()}               # 90-degree turn to the right


def move(s, a):
    nxt = (s[0] + MOVES[a][0], s[1] + MOVES[a][1])
    return nxt if nxt in STATES else s                # walls and edges: stay put


def outcomes(s, a):
    """Noisy transition model: 0.8 intended, 0.1 slip left, 0.1 slip right."""
    return [(0.8, move(s, a)), (0.1, move(s, LEFT[a])), (0.1, move(s, RIGHT[a]))]


def q_value(s, a, V):
    return sum(p * (REWARD + GAMMA * V[s2]) for p, s2 in outcomes(s, a))


def value_iteration(theta=1e-6):
    """Repeat the Bellman update for every state until the largest change < theta."""
    V = {s: TERMINALS.get(s, 0.0) for s in STATES}
    while True:
        delta, new = 0.0, {}
        for s in STATES:
            new[s] = TERMINALS[s] if s in TERMINALS else max(q_value(s, a, V) for a in MOVES)
            delta = max(delta, abs(new[s] - V[s]))
        V = new
        if delta < theta:
            return V


def extract_policy(V):
    return {s: max(MOVES, key=lambda a: q_value(s, a, V))
            for s in STATES if s not in TERMINALS}


if __name__ == "__main__":
    V = value_iteration()
    policy = extract_policy(V)
    print("Utilities (top row first):")
    for y in (2, 1, 0):
        print("  ".join(f"{V[(x, y)]:6.3f}" if (x, y) in V else "  wall" for x in range(4)))
    print("Policy:")
    for y in (2, 1, 0):
        print("  ".join(policy.get((x, y), "*" if (x, y) in TERMINALS else "#") for x in range(4)))
