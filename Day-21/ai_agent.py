"""Day 21: Classical planning - STRIPS actions with preconditions and effects."""
from collections import deque
from dataclasses import dataclass
from itertools import permutations


@dataclass(frozen=True)
class Action:
    name: str
    pre: frozenset
    add: frozenset
    delete: frozenset

    def applicable(self, state):
        return self.pre <= state

    def apply(self, state):
        return (state - self.delete) | self.add


ROOMS = ["hall", "kitchen", "lab"]


def ground_actions():
    """Instantiate the schemas move(x,y), pick(box,r), drop(box,r) for every room."""
    acts = []
    for x, y in permutations(ROOMS, 2):
        acts.append(Action(f"move({x},{y})", frozenset({f"at(robot,{x})"}),
                           frozenset({f"at(robot,{y})"}), frozenset({f"at(robot,{x})"})))
    for r in ROOMS:
        acts.append(Action(f"pick(box,{r})",
                           frozenset({f"at(robot,{r})", f"at(box,{r})"}),
                           frozenset({"holding(box)"}), frozenset({f"at(box,{r})"})))
        acts.append(Action(f"drop(box,{r})",
                           frozenset({f"at(robot,{r})", "holding(box)"}),
                           frozenset({f"at(box,{r})"}), frozenset({"holding(box)"})))
    return acts


def plan(init, goal, actions):
    """Breadth-first progression search through the space of states."""
    frontier, seen = deque([(init, [])]), {init}
    while frontier:
        state, steps = frontier.popleft()
        if goal <= state:
            return steps
        for a in actions:
            if a.applicable(state):
                nxt = a.apply(state)
                if nxt not in seen:
                    seen.add(nxt)
                    frontier.append((nxt, steps + [a.name]))
    return None


if __name__ == "__main__":
    init = frozenset({"at(robot,hall)", "at(box,kitchen)"})
    goal = frozenset({"at(box,lab)"})
    solution = plan(init, goal, ground_actions())
    print("Plan length:", len(solution))
    for i, step in enumerate(solution, 1):
        print(f"  {i}. {step}")
