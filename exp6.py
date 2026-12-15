
def dfs(a, b, visited, path):
    if (a, b) in visited:
        return False

    visited.add((a, b))
    path.append((a, b))

    if a == 2 or b == 2:
        return True

    next_states = [
        (4, b),                  # Fill jug A
        (a, 3),                  # Fill jug B
        (0, b),                  # Empty jug A
        (a, 0),                  # Empty jug B
        (a - min(a, 3-b), b + min(a, 3-b)),  # Pour A to B
        (a + min(b, 4-a), b - min(b, 4-a))   # Pour B to A
    ]

    for x, y in next_states:
        if dfs(x, y, visited, path):
            return True

    path.pop()
    return False


visited = set()
path = []

if dfs(0, 0, visited, path):
    print("Solution path:")
    for state in path:
        print(state)
else:
    print("No solution found")
