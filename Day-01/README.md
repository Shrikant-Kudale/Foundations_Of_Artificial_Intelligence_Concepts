# Day 01: History of AI, Turing Test, Chinese Room & Rationality Foundations

**Date:** 2025-06-01  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 1  |  **Navigation:** [Day-02 >](../Day-02/README.md)

## Overview

Artificial Intelligence asks how we can build machines that think or act intelligently. Russell & Norvig organise definitions along two axes: *thinking vs. acting* and *humanly vs. rationally*. This course adopts the **rational agent** view: an agent that does the right thing, measured by expected performance.

## Key Concepts

- **Timeline**: Dartmouth workshop (1956), early symbolic AI, the first AI winter (1970s), expert systems (1980s), the statistical/probabilistic turn (1990s), and the deep-learning era (2010s+).
- **Turing Test (1950)**: a machine passes if a human interrogator cannot reliably tell its text replies from a human's. It operationalises *acting humanly*.
- **Chinese Room (Searle, 1980)**: a person follows a rulebook to answer Chinese questions without understanding Chinese. Argues that symbol manipulation alone is not understanding (a critique of *strong AI*).
- **Rationality**: a rational agent selects the action expected to maximise its performance measure, given its percept history and built-in knowledge. Rational does not mean omniscient or perfect.

## Formulas

$a^* = \arg\max_{a} \; \mathbb{E}[\text{performance} \mid a] = \arg\max_a \sum_{o} P(o \mid a)\,U(o)$

## Worked Walkthrough

Decision tree for the umbrella example in `ai_agent.py`:

```
action: umbrella      -> 0.3 * 5   + 0.7 * 8  = 7.1
action: no umbrella   -> 0.3 * -10 + 0.7 * 10 = 4.0
rational choice = umbrella (highest expected performance)
```
The Chinese Room is modelled as a dictionary lookup: it answers known questions with no representation of meaning, yet can fool a naive judge that prefers longer replies.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 01: Turing Test, the Chinese Room and rationality foundations."""
import random

# --- Part 1: a "Chinese Room" that only shuffles symbols (no understanding) ---
RULEBOOK = {
    "hello": "hi there, nice to meet you",
    "how are you": "i am doing well, thank you for asking",
    "what is ai": "the study of agents that perceive and act",
    "bye": "goodbye",
}


def chinese_room(message):
    """Look the input symbols up in the rulebook; otherwise use a stock reply."""
    key = message.lower().strip("?!. ")
    return RULEBOOK.get(key, "please say that again")


# --- Part 2: a toy Turing-test judge ---
def human_reply(message):
    """Simulated human: answers in a varied, free-form way."""
    options = ["hmm, let me think about that for a second",
               "good question, honestly i am not sure",
               chinese_room(message)]
    return random.choice(options)


def interrogate(questions, trials=500):
    """The judge guesses that the LONGER reply came from the human.
    Returns how often the machine fooled the judge (was judged human)."""
    fooled = 0
    for _ in range(trials):
        q = random.choice(questions)
        machine, human = chinese_room(q), human_reply(q)
        if len(machine.split()) >= len(human.split()):
            fooled += 1
    return fooled / trials


# --- Part 3: a rational agent maximises EXPECTED performance ---
def expected_performance(action, outcomes):
    return sum(prob * score for prob, score in outcomes[action])


def rational_choice(outcomes):
    return max(outcomes, key=lambda a: expected_performance(a, outcomes))


if __name__ == "__main__":
    random.seed(1)
    qs = list(RULEBOOK) + ["tell me a joke"]
    print("Machine judged human:", interrogate(qs))
    outcomes = {
        "umbrella": [(0.3, 5), (0.7, 8)],        # (probability, performance score)
        "no umbrella": [(0.3, -10), (0.7, 10)],
    }
    for a in outcomes:
        print(a, "->", expected_performance(a, outcomes))
    print("Rational choice:", rational_choice(outcomes))
```

## Practical Library Usage

`random` drives the simulated judge and the simulated human; `dict.get` gives the rulebook lookup with a default; `max(..., key=...)` implements the arg-max over actions.

## Practice Exercises

1. Add three more rulebook entries. Does the judge become easier or harder to fool?
2. Change the probabilities in `outcomes` so that *no umbrella* becomes rational. At what rain probability do the actions tie?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-01): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-01): Clarified the complexity discussion.
