"""Day 06: DFS, Depth-Limited Search and Iterative Deepening (IDDFS)."""
from itertools import count

# A small tree: each node maps to its children (the goal is node "K")
TREE = {
    "A": ["B", "C", "D"], "B": ["E", "F"], "C": ["G"], "D": ["H", "I"],
    "E": [], "F": ["J"], "G": [], "H": [], "I": ["K"], "J": [], "K": [],
}
CUTOFF = "cutoff"


def dfs(node, goal, path=None):
    """Plain recursive DFS (LIFO behaviour via the call stack)."""
    path = (path or []) + [node]
    if node == goal:
        return path
    for child in TREE[node]:
        found = dfs(child, goal, path)
        if found:
            return found
    return None


def depth_limited(node, goal, limit, path=None):
    """Returns a path, None (no solution below here) or CUTOFF (limit reached)."""
    path = (path or []) + [node]
    if node == goal:
        return path
    if limit == 0:
        return CUTOFF
    cutoff_seen = False
    for child in TREE[node]:
        result = depth_limited(child, goal, limit - 1, path)
        if result == CUTOFF:
            cutoff_seen = True
        elif result is not None:
            return result
    return CUTOFF if cutoff_seen else None


def iterative_deepening(start, goal):
    """Run DLS with limits 0, 1, 2, ...: BFS completeness with DFS memory use."""
    for limit in count():
        result = depth_limited(start, goal, limit)
        print(f"  limit={limit}: {result}")
        if result != CUTOFF:
            return result


if __name__ == "__main__":
    print("DFS:", dfs("A", "K"))
    print("DLS(limit=2):", depth_limited("A", "K", 2))
    print("IDDFS:")
    print("Solution:", iterative_deepening("A", "K"))
