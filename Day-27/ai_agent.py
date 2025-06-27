"""Day 27: Temporal models - Markov assumption, HMM filtering and Viterbi."""
STATES = ("Rain", "Sun")
START = {"Rain": 0.5, "Sun": 0.5}
TRANS = {"Rain": {"Rain": 0.7, "Sun": 0.3}, "Sun": {"Rain": 0.3, "Sun": 0.7}}
EMIT = {"Rain": {"umbrella": 0.9, "none": 0.1}, "Sun": {"umbrella": 0.2, "none": 0.8}}


def forward_filter(observations):
    """Filtering: P(X_t | e_1..t) by predict -> update -> normalise at every step."""
    belief, history = dict(START), []
    for t, obs in enumerate(observations):
        if t > 0:      # predict using the Markov assumption P(X_t | X_{t-1})
            belief = {s: sum(belief[p] * TRANS[p][s] for p in STATES) for s in STATES}
        belief = {s: belief[s] * EMIT[s][obs] for s in STATES}   # update with evidence
        z = sum(belief.values())
        belief = {s: v / z for s, v in belief.items()}           # normalise
        history.append(belief)
    return history


def viterbi(observations):
    """Most likely hidden state sequence via dynamic programming + back-pointers."""
    prob = {s: START[s] * EMIT[s][observations[0]] for s in STATES}
    back = []
    for obs in observations[1:]:
        new_prob, pointers = {}, {}
        for s in STATES:
            prev = max(STATES, key=lambda p: prob[p] * TRANS[p][s])
            new_prob[s] = prob[prev] * TRANS[prev][s] * EMIT[s][obs]
            pointers[s] = prev
        prob = new_prob
        back.append(pointers)
    last = max(STATES, key=prob.get)
    best_prob = prob[last]
    path = [last]
    for pointers in reversed(back):
        last = pointers[last]
        path.append(last)
    return path[::-1], best_prob


if __name__ == "__main__":
    obs = ["umbrella", "umbrella", "none"]
    for t, belief in enumerate(forward_filter(obs), 1):
        print(f"t={t} obs={obs[t - 1]:8s} belief={ {s: round(p, 3) for s, p in belief.items()} }")
    path, p = viterbi(obs)
    print("Viterbi path:", path, "| joint probability:", round(p, 5))
