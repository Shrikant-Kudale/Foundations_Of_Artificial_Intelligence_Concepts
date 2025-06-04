"""Day 04: Formulating state-space search problems (Missionaries & Cannibals)."""
import math
from collections import deque


class Problem:
    """Abstract search problem: initial state, actions, transition model, goal test, cost."""
    def __init__(self, initial, goal):
        self.initial, self.goal = initial, goal

    def actions(self, state):
        raise NotImplementedError

    def result(self, state, action):
        raise NotImplementedError

    def goal_test(self, state):
        return state == self.goal

    def step_cost(self, state, action):
        return 1


class Missionaries(Problem):
    """State = (missionaries on left bank, cannibals on left bank, boat on left? 1/0)."""
    MOVES = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]   # (missionaries, cannibals) in boat

    def __init__(self, n=3):
        super().__init__((n, n, 1), (0, 0, 0))
        self.n = n

    def safe(self, m, c):
        """Cannibals may never outnumber missionaries on a bank that has missionaries."""
        n = self.n
        if not (0 <= m <= n and 0 <= c <= n):
            return False
        return (m == 0 or m >= c) and (n - m == 0 or n - m >= n - c)

    def actions(self, state):
        m, c, boat = state
        sign = 1 if boat == 1 else -1
        return [(dm, dc) for dm, dc in self.MOVES
                if self.safe(m - sign * dm, c - sign * dc)]

    def result(self, state, action):
        m, c, boat = state
        sign = 1 if boat == 1 else -1
        return (m - sign * action[0], c - sign * action[1], 1 - boat)


def reachable_states(problem):
    """Enumerate the whole state space with a queue (graph-search bookkeeping)."""
    seen, frontier = {problem.initial}, deque([problem.initial])
    while frontier:
        state = frontier.popleft()
        for a in problem.actions(state):
            nxt = problem.result(state, a)
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    return seen


if __name__ == "__main__":
    p = Missionaries()
    space = reachable_states(p)
    print("Reachable states:", len(space), "| goal reachable:", p.goal in space)
    print("Actions from start:", p.actions(p.initial))
    print("8-puzzle states (9!/2 reachable):", math.factorial(9) // 2)
    print("Vacuum world states (2 locations x 2^2 dirt):", 2 * 2 ** 2)
