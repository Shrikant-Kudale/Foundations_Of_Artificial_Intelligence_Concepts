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
