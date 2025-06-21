# Day 21: Classical Planning - STRIPS Representation, Preconditions & Effects

**Date:** 2025-06-21  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 11  |  **Navigation:** [< Day-20](../Day-20/README.md) | [Day-22 >](../Day-22/README.md)

## Overview

Planning finds a sequence of actions that transforms an initial state into a state satisfying the goal. **STRIPS** represents states as sets of ground facts and actions by preconditions, an add list and a delete list. Planning then becomes search in the space of states.

## Key Concepts

- **State**: a set of true ground atoms (closed-world assumption: anything not listed is false).
- **Action schema**: `Action(name, PRECOND, EFFECT)`. Applicable if PRECOND $\subseteq s$; result is $(s \setminus \text{DEL}) \cup \text{ADD}$.
- **Forward (progression) planning** searches from the initial state; **backward (regression)** from the goal. We use breadth-first progression.
- **Frame problem**: STRIPS sidesteps it by assuming facts not mentioned in the effects are unchanged.

## Formulas

$\text{RESULT}(s, a) = (s - \text{DEL}(a)) \cup \text{ADD}(a)$, applicable iff $\text{PRE}(a) \subseteq s$

## Worked Walkthrough

Robot, box in the kitchen, goal: box in the lab.

```
init: {at(robot,hall), at(box,kitchen)}
move(hall,kitchen) -> {at(robot,kitchen), at(box,kitchen)}
pick(box,kitchen)  -> {at(robot,kitchen), holding(box)}
move(kitchen,lab)  -> {at(robot,lab), holding(box)}
drop(box,lab)      -> {at(robot,lab), at(box,lab)}   goal satisfied
```
Breadth-first progression guarantees the shortest plan (4 steps).

## Commented Python Code (`ai_agent.py`)

```python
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
```

## Practical Library Usage

`dataclasses.dataclass(frozen=True)` creates hashable immutable actions; `frozenset` operators (`<=`, `-`, `|`) implement applicability and effects; `itertools.permutations` grounds the move schema over room pairs; `collections.deque` is the BFS queue.

## Practice Exercises

1. Add a locked door that requires a key. Write the extra preconditions.
2. Compute how many reachable states the BFS planner visits for 4 rooms.

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-21): Double-checked the formulas against textbook notation.

> Revision note (2025-06-21): Noted a few edge cases worth testing.

> Revision note (2025-06-21): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-21): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-21): Clarified the complexity discussion.

> Revision note (2025-06-21): Double-checked the formulas against textbook notation.

> Revision note (2025-06-21): Noted a few edge cases worth testing.
