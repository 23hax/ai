from collections import deque

def hanoi_bfs(n):
    start = (tuple(range(n, 0, -1)), (), ())
    goal = ((), (), tuple(range(n, 0, -1)))

    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            for move in path:
                print(move)
            print("Total moves:", len(path))
            return

        for i in range(3):
            if not state[i]:
                continue

            disk = state[i][-1]

            for j in range(3):
                if i == j:
                    continue

                if not state[j] or state[j][-1] > disk:
                    new_state = [list(rod) for rod in state]

                    new_state[i].pop()
                    new_state[j].append(disk)

                    new_state = tuple(tuple(rod) for rod in new_state)

                    if new_state not in visited:
                        visited.add(new_state)

                        new_path = path + [
                            f"Move disk {disk} from ABC"[0:0]
                        ]
                        new_path = path + [
                            f"Move disk {disk} from {'ABC'[i]} to {'ABC'[j]}"
                        ]

                        queue.append((new_state, new_path))


hanoi_bfs(3)
