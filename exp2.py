
import heapq

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    return sum(1 for i in range(9) if state[i] != 0 and state[i] != goal[i])

def astar(start):
    pq = [(heuristic(start), 0, start)]
    visited = set()

    while pq:
        f, g, state = heapq.heappop(pq)

        if state == goal:
            print("Goal Reached:", state)
            return

        if state in visited:
            continue
        visited.add(state)

        zero = state.index(0)

        for move in [-3, 3, -1, 1]:
            new = zero + move

            if 0 <= new < 9 and not (move == -1 and zero % 3 == 0) and not (move == 1 and zero % 3 == 2):
                s = list(state)
                s[zero], s[new] = s[new], s[zero]
                s = tuple(s)

                if s not in visited:
                    heapq.heappush(pq, (g + 1 + heuristic(s), g + 1, s))

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
astar(start)
