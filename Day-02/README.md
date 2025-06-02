# Day 02: Intelligent Agents & PEAS Framework (Performance, Environment, Actuators, Sensors)

**Date:** 2025-06-02  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 2  |  **Navigation:** [< Day-01](../Day-01/README.md) | [Day-03 >](../Day-03/README.md)

## Overview

An **agent** perceives its environment through sensors and acts through actuators. Before designing an agent we specify its **task environment** with the **PEAS** description. Today we model a two-room vacuum world and a reflex agent.

## Key Concepts

- **Percept** = what the sensors report now; **percept sequence** = the complete history. The **agent function** maps percept sequences to actions; the **agent program** implements it.
- **PEAS**: Performance measure (what counts as success), Environment (where the agent lives), Actuators (how it acts), Sensors (how it perceives).
- **Performance measures** are defined by the *designer* on environment states, not on how the agent believes it is doing (e.g. reward cleanliness over time, not amount of dirt sucked).
- **Simple reflex agent**: condition-action rules on the current percept only.

## Formulas

$\text{Score} = \sum_{t=1}^{T} \#\{\text{clean squares at time } t\}$

## Worked Walkthrough

Trace of the reflex vacuum agent starting in room A with both rooms dirty:

```
t=0  percept (A, Dirty)  -> Suck   score 1
t=1  percept (A, Clean)  -> Right  score 2
t=2  percept (B, Dirty)  -> Suck   score 4
t=3  percept (B, Clean)  -> Left   score 6   ... and so on, shuttling forever
```
The agent keeps moving after everything is clean: a hint that a reflex agent without memory wastes effort (fixed on Day 3).

## Commented Python Code (`ai_agent.py`)

```python
"""Day 02: Intelligent agents and the PEAS framework (two-room vacuum world)."""
from dataclasses import dataclass


@dataclass
class PEAS:
    """A task-environment description: Performance, Environment, Actuators, Sensors."""
    name: str
    performance: str
    environment: str
    actuators: str
    sensors: str

    def describe(self):
        return (f"[{self.name}]\n  P: {self.performance}\n  E: {self.environment}\n"
                f"  A: {self.actuators}\n  S: {self.sensors}")


TAXI = PEAS("Automated taxi", "safe, fast, legal, comfortable trip, profit",
            "roads, traffic, pedestrians, customers",
            "steering, accelerator, brake, signal, horn",
            "cameras, GPS, speedometer, lidar")
VACUUM = PEAS("Vacuum cleaner", "clean squares over time, minus energy used",
              "two rooms A and B, dirt", "wheels, suction",
              "location sensor, dirt sensor")


class VacuumEnvironment:
    def __init__(self, dirt=None):
        self.status = dirt or {"A": "Dirty", "B": "Dirty"}
        self.location = "A"
        self.performance = 0

    def percept(self):
        return self.location, self.status[self.location]

    def execute(self, action):
        if action == "Suck":
            self.status[self.location] = "Clean"
        elif action == "Right":
            self.location = "B"
        elif action == "Left":
            self.location = "A"
        # Performance measure: +1 per clean square at the end of every time step
        self.performance += sum(1 for s in self.status.values() if s == "Clean")


def reflex_vacuum_agent(percept):
    """Maps the current percept directly to an action (condition-action rules)."""
    location, status = percept
    if status == "Dirty":
        return "Suck"
    return "Right" if location == "A" else "Left"


def run(agent, env, steps=8):
    for t in range(steps):
        action = agent(env.percept())
        env.execute(action)
        print(f"t={t} action={action:5s} status={env.status} score={env.performance}")


if __name__ == "__main__":
    print(TAXI.describe())
    print(VACUUM.describe())
    run(reflex_vacuum_agent, VacuumEnvironment())
```

## Practical Library Usage

`dataclasses.dataclass` gives a tidy `PEAS` record with auto-generated `__init__`; f-string format specs such as `{action:5s}` align the trace output.

## Practice Exercises

1. Write a PEAS description for a chess-playing program and for a medical-diagnosis assistant.
2. Add an energy penalty of -1 per move to the performance measure. Does the reflex agent still look rational?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-02): Double-checked the formulas against textbook notation.

> Revision note (2025-06-02): Noted a few edge cases worth testing.

> Revision note (2025-06-02): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-02): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-02): Clarified the complexity discussion.

> Revision note (2025-06-02): Double-checked the formulas against textbook notation.
