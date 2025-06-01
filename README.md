# Foundations-of-Artificial-Intelligence-Concepts

A 30-day, undergraduate-level tour of classical Artificial Intelligence, following the structure of
Russell & Norvig's *Artificial Intelligence: A Modern Approach*. Each day (1-30 June 2025) has a
concept guide, a short commented Python implementation (35-80 lines, standard library only) and metadata.

## Topics covered
Intelligent agents, uninformed and informed search, local search, adversarial games, constraint
satisfaction, propositional and first-order logic, classical planning, probabilistic reasoning,
Bayesian networks, temporal models, decision theory and reinforcement-learning basics.

## Daily structure
```
Day-XX/
  README.md       concept guide, formulas, walkthrough, code listing, exercises
  ai_agent.py     the algorithm (run it yourself: python ai_agent.py)
  metadata.json   day, date, topic and five suggested commit messages
```

## Curriculum
| Day | Date | Topic |
|-----|------|-------|
| [Day-01](Day-01/README.md) | 2025-06-01 | History of AI, Turing Test, Chinese Room & Rationality Foundations |
| [Day-02](Day-02/README.md) | 2025-06-02 | Intelligent Agents & PEAS Framework (Performance, Environment, Actuators, Sensors) |
| [Day-03](Day-03/README.md) | 2025-06-03 | Environment Properties & Agent Types (Reflex, Model, Goal, Utility-Based) |
| [Day-04](Day-04/README.md) | 2025-06-04 | Formulating State-Space Search Problems (8-Puzzle, Vacuum World, Missionaries) |
| [Day-05](Day-05/README.md) | 2025-06-05 | Uninformed Search - Breadth-First Search (BFS) & Uniform-Cost Search (UCS) |
| [Day-06](Day-06/README.md) | 2025-06-06 | Uninformed Search - Depth-First Search (DFS), Depth-Limited & Iterative Deepening (IDDFS) |
| [Day-07](Day-07/README.md) | 2025-06-07 | Informed Search - Greedy Best-First Search & Heuristic Functions |
| [Day-08](Day-08/README.md) | 2025-06-08 | A* Search Algorithm - Admissibility, Consistency & Manhattan/Euclidean Heuristics |
| [Day-09](Day-09/README.md) | 2025-06-09 | Local Search - Hill Climbing, Random Restarts & Simulated Annealing |
| [Day-10](Day-10/README.md) | 2025-06-10 | Local Beam Search & Intro to Genetic Algorithms in State Space |
| [Day-11](Day-11/README.md) | 2025-06-11 | Adversarial Search - Zero-Sum Games & Minimax Decision Algorithm |
| [Day-12](Day-12/README.md) | 2025-06-12 | Alpha-Beta Pruning - Cutting Game Tree Branching Factor ($O(b^{d/2})$) |
| [Day-13](Day-13/README.md) | 2025-06-13 | Stochastic Games - Expectiminimax & Monte Carlo Tree Search (MCTS) Intuition |
| [Day-14](Day-14/README.md) | 2025-06-14 | Constraint Satisfaction Problems (CSPs) - Map Coloring & N-Queens Formulation |
| [Day-15](Day-15/README.md) | 2025-06-15 | CSP Heuristics - MRV (Minimum Remaining Values), Degree & Least Constraining Value |
| [Day-16](Day-16/README.md) | 2025-06-16 | Constraint Propagation - Forward Checking & AC-3 Arc Consistency |
| [Day-17](Day-17/README.md) | 2025-06-17 | Knowledge-Based Agents - Wumpus World & Propositional Logic Syntax/Semantics |
| [Day-18](Day-18/README.md) | 2025-06-18 | Propositional Inference - Truth Table Enumeration, Modus Ponens & Resolution |
| [Day-19](Day-19/README.md) | 2025-06-19 | Forward Chaining vs. Backward Chaining in Rule-Based Expert Systems |
| [Day-20](Day-20/README.md) | 2025-06-20 | First-Order Logic (FOL) - Quantifiers, Predicates & Unification Basics |
| [Day-21](Day-21/README.md) | 2025-06-21 | Classical Planning - STRIPS Representation, Preconditions & Effects |
| [Day-22](Day-22/README.md) | 2025-06-22 | Partial-Order Planning & Means-Ends Analysis |
| [Day-23](Day-23/README.md) | 2025-06-23 | Acting Under Uncertainty - Axioms of Probability & Joint Distributions |
| [Day-24](Day-24/README.md) | 2025-06-24 | Bayes' Rule & Naive Bayes Classifier From Scratch for Text Filtering |
| [Day-25](Day-25/README.md) | 2025-06-25 | Bayesian Belief Networks - Conditional Independence & D-Separation |
| [Day-26](Day-26/README.md) | 2025-06-26 | Exact & Approximate Inference in Bayesian Networks (Prior/Rejection Sampling) |
| [Day-27](Day-27/README.md) | 2025-06-27 | Temporal Models - Markov Assumption, Hidden Markov Models (HMM) & Viterbi Basics |
| [Day-28](Day-28/README.md) | 2025-06-28 | Decision Theory - Expected Utility, Value of Information & Decision Trees |
| [Day-29](Day-29/README.md) | 2025-06-29 | Reinforcement Learning Intuition - Gridworld MDP, Rewards & Value Iteration |
| [Day-30](Day-30/README.md) | 2025-06-30 | Capstone - A* Grid Navigator & Minimax Tic-Tac-Toe AI Agent Suite |

## Requirements
Python 3.8 or newer. Only the standard library is used: `heapq`, `collections`, `itertools`,
`random`, `math`, plus `dataclasses`, `copy` and `json`.

## Optional: backdated commit pipeline
`backdate_commit_pipeline.py` is an interactive helper that turns this folder into a Git repository with
a commit history spread across 2025-06-01 to 2025-06-30. It asks for your empty GitHub repository URL
and a minimum and maximum number of commits per day, creates the commits with daytime timestamps in
the +05:30 time zone, and only pushes after you confirm.

```
python backdate_commit_pipeline.py
```
Note: backdated commits carry artificial dates. Use the pipeline for personal organisation or practice,
and be open about it if you share the repository with others.

## Suggested study routine
Read the day's README, trace the walkthrough on paper, then read and run `ai_agent.py`. Finish by
attempting the exercises and modifying the code.
