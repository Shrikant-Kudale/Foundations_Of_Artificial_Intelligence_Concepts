"""Day 26: Exact (enumeration) and approximate (rejection sampling) inference."""
import random

# Burglary network CPTs
P_B, P_E = 0.001, 0.002
P_A = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}      # P(JohnCalls | Alarm)
P_M = {True: 0.70, False: 0.01}      # P(MaryCalls | Alarm)


def bern(p):
    return random.random() < p


def joint(b, e, a, j, m):
    """Full joint = product of local conditional probabilities."""
    p = (P_B if b else 1 - P_B) * (P_E if e else 1 - P_E)
    p *= P_A[(b, e)] if a else 1 - P_A[(b, e)]
    p *= P_J[a] if j else 1 - P_J[a]
    p *= P_M[a] if m else 1 - P_M[a]
    return p


def enumeration_ask(j=True, m=True):
    """Exact P(Burglary=true | j, m): sum out the hidden variables E and A."""
    dist = {b: sum(joint(b, e, a, j, m) for e in (True, False) for a in (True, False))
            for b in (True, False)}
    return dist[True] / sum(dist.values())            # normalise


def prior_sample():
    """Sample every variable in topological order."""
    b, e = bern(P_B), bern(P_E)
    a = bern(P_A[(b, e)])
    return {"B": b, "E": e, "A": a, "J": bern(P_J[a]), "M": bern(P_M[a])}


def rejection_sampling(evidence, n=200_000):
    """Keep only samples that agree with the evidence; estimate P(B=true | evidence)."""
    counts = {True: 0, False: 0}
    for _ in range(n):
        s = prior_sample()
        if all(s[k] == v for k, v in evidence.items()):
            counts[s["B"]] += 1
    accepted = sum(counts.values())
    return (counts[True] / accepted if accepted else float("nan")), accepted


if __name__ == "__main__":
    random.seed(2024)
    print("Exact (enumeration):", round(enumeration_ask(), 4))
    estimate, accepted = rejection_sampling({"J": True, "M": True})
    print(f"Rejection sampling : {estimate:.4f} using {accepted} accepted samples")
