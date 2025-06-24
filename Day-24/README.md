# Day 24: Bayes' Rule & Naive Bayes Classifier From Scratch for Text Filtering

**Date:** 2025-06-24  |  **Textbook:** Russell & Norvig, *AIMA* (4th ed.), Ch. 12  |  **Navigation:** [< Day-23](../Day-23/README.md) | [Day-25 >](../Day-25/README.md)

## Overview

Bayes' rule inverts conditional probabilities: from the likelihood of evidence given a cause to the probability of the cause given evidence. A **Naive Bayes** classifier assumes features are conditionally independent given the class, which makes learning and inference trivial and surprisingly effective for spam filtering.

## Key Concepts

- **Bayes' rule**: $P(c \mid x) = \dfrac{P(x \mid c)\,P(c)}{P(x)}$. The evidence $P(x)$ is a normalising constant.
- **Naive assumption**: $P(w_1, \dots, w_n \mid c) = \prod_i P(w_i \mid c)$.
- **Laplace smoothing** avoids zero probabilities for unseen words: add $\alpha$ to every count.
- **Log-space**: sum log-probabilities to avoid numerical underflow; convert back with the soft-max trick.

## Formulas

$P(c \mid w_{1..n}) \propto P(c)\prod_{i} P(w_i \mid c)$

$P(w \mid c) = \dfrac{\text{count}(w,c) + \alpha}{\sum_{w'} \text{count}(w',c) + \alpha |V|}$

$\log P(c \mid x) = \log P(c) + \sum_i \log P(w_i \mid c) + \text{const}$

## Worked Walkthrough

Training: 3 spam and 3 ham messages. Classify "win money":

```
P(spam)=0.5  P(ham)=0.5
P(win|spam)  = (2+1)/(10+1*V)   P(win|ham)  = (0+1)/(10+1*V)
P(money|spam)= (2+1)/(10+1*V)   P(money|ham)= (0+1)/(10+1*V)
spam score >> ham score  -> classified as spam
```
`predict` returns the winning label and normalised posterior probabilities.

## Commented Python Code (`ai_agent.py`)

```python
"""Day 24: Bayes' rule and a Naive Bayes spam filter built from scratch."""
import math
from collections import Counter, defaultdict

TRAIN = [
    ("win money now", "spam"), ("free prize win now", "spam"),
    ("cheap money offer", "spam"), ("meeting at noon", "ham"),
    ("lunch tomorrow at noon", "ham"), ("project meeting notes", "ham"),
]


class NaiveBayes:
    def __init__(self, alpha=1.0):
        self.alpha = alpha                            # Laplace smoothing constant
        self.class_counts = Counter()
        self.word_counts = defaultdict(Counter)
        self.vocab = set()

    def fit(self, data):
        for text, label in data:
            self.class_counts[label] += 1
            for word in text.split():
                self.word_counts[label][word] += 1
                self.vocab.add(word)

    def log_posterior(self, text, label):
        """log P(c) + sum_i log P(w_i | c); the evidence P(text) is dropped (constant)."""
        total = sum(self.word_counts[label].values())
        score = math.log(self.class_counts[label] / sum(self.class_counts.values()))
        for word in text.split():
            numerator = self.word_counts[label][word] + self.alpha
            score += math.log(numerator / (total + self.alpha * len(self.vocab)))
        return score

    def predict(self, text):
        scores = {c: self.log_posterior(text, c) for c in self.class_counts}
        best = max(scores, key=scores.get)
        m = max(scores.values())                      # soft-max trick for stability
        z = sum(math.exp(s - m) for s in scores.values())
        return best, {c: math.exp(s - m) / z for c, s in scores.items()}


if __name__ == "__main__":
    model = NaiveBayes()
    model.fit(TRAIN)
    print("Vocabulary size:", len(model.vocab))
    for message in ["win money", "meeting at noon", "free lunch meeting", "cheap prize now"]:
        label, probs = model.predict(message)
        print(f"{message!r:22} -> {label:4s} {({k: round(v, 3) for k, v in probs.items()})}")
```

## Practical Library Usage

`collections.Counter` and `defaultdict(Counter)` hold class and word counts; `math.log`/`math.exp` implement log-space scoring and the stable normalisation; `set` collects the vocabulary size |V|.

## Practice Exercises

1. Classify 'meeting money'. How do prior and likelihoods balance?
2. Set alpha=0 and classify a message with an unseen word. What goes wrong?

## How to Run

From inside this folder run `python ai_agent.py` (Python 3.8+, standard library only). Read the code and trace the walkthrough by hand first, then compare with the program output.

> Revision note (2025-06-24): Double-checked the formulas against textbook notation.

> Revision note (2025-06-24): Noted a few edge cases worth testing.

> Revision note (2025-06-24): Reviewed the walkthrough and tightened the wording.

> Revision note (2025-06-24): Added a reminder to trace the example by hand before running it.

> Revision note (2025-06-24): Clarified the complexity discussion.

> Revision note (2025-06-24): Double-checked the formulas against textbook notation.
