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
