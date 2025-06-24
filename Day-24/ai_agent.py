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
