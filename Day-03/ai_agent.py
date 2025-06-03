"""Day 03: Environment properties and the four basic agent types."""
import random

PROPERTIES = {"observable": "partial", "agents": 1, "deterministic": True, "episodic": False}


class Env:
    """1-D corridor of n squares; the agent only senses its own square."""
    def __init__(self, n=5, p=0.5):
        self.n, self.pos, self.score = n, 0, 0
        self.dirt = {i for i in range(n) if random.random() < p}

    def percept(self):
        return self.pos, self.pos in self.dirt

    def step(self, action):
        if action == "suck" and self.pos in self.dirt:
            self.dirt.discard(self.pos)
            self.score += 10
        elif action in ("left", "right"):
            self.pos = max(0, self.pos - 1) if action == "left" else min(self.n - 1, self.pos + 1)
            self.score -= 1


class ReflexAgent:
    def act(self, percept):
        return "suck" if percept[1] else random.choice(["left", "right"])


class ModelBasedAgent:
    """Keeps an internal direction and sweeps the corridor end to end."""
    def __init__(self, n):
        self.n, self.direction = n, "right"

    def act(self, percept):
        pos, dirty = percept
        if pos in (0, self.n - 1):                 # bounce off the corridor ends
            self.direction = "right" if pos == 0 else "left"
        return "suck" if dirty else self.direction


class GoalBasedAgent:
    """Goal: have seen every square. Heads for the nearest unseen one."""
    def __init__(self, n):
        self.n, self.seen = n, set()

    def act(self, percept):
        pos, dirty = percept
        if dirty:
            return "suck"
        self.seen.add(pos)
        unseen = [i for i in range(self.n) if i not in self.seen]
        return self.choose(pos, unseen) if unseen else "noop"

    def choose(self, pos, unseen):
        return "right" if min(unseen, key=lambda i: abs(i - pos)) > pos else "left"


class UtilityAgent(GoalBasedAgent):
    """Scores each candidate move with a utility instead of a fixed rule."""
    def choose(self, pos, unseen):
        def utility(move):
            new = max(0, pos - 1) if move == "left" else min(self.n - 1, pos + 1)
            return -1 + 5 / (1 + min(abs(new - u) for u in unseen))
        return max(("left", "right"), key=utility)


def run(agent, steps=15):
    env = Env()
    for _ in range(steps):
        env.step(agent.act(env.percept()))
    return env.score


if __name__ == "__main__":
    random.seed(3)
    print("Environment:", PROPERTIES)
    for name, agent in [("reflex", ReflexAgent()), ("model", ModelBasedAgent(5)),
                        ("goal", GoalBasedAgent(5)), ("utility", UtilityAgent(5))]:
        print(f"{name:8s} score = {run(agent)}")
