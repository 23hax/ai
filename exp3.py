
def alphabeta(depth, node, maximizing, values, alpha, beta):

    if depth == 3:
        print("Visiting leaf:", values[node])
        return values[node]

    if maximizing:
        best = float('-inf')
        print("MAX node:", node)

        for i in range(2):
            val = alphabeta(depth + 1, node * 2 + i, False,
                            values, alpha, beta)

            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Pruning at MAX node:", node)
                break

        return best

    else:
        best = float('inf')
        print("MIN node:", node)

        for i in range(2):
            val = alphabeta(depth + 1, node * 2 + i, True,
                            values, alpha, beta)

            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                print("Pruning at MIN node:", node)
                break

        return best


values = [3, 5, 6, 9, 1, 2, 0, -1]

result = alphabeta(0, 0, True, values,
                   float('-inf'), float('inf'))

print("Optimal value:", result)
