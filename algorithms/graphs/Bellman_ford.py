def bellman_ford(vertices, edges, start):
    distances = [float('inf')] * vertices
    distances[start] = 0

    for i in range(vertices - 1):
        for u, v, w in edges:
            if distances[u] != float('inf'):
                if distances[u] + w < distances[v]:
                    distances[v] = distances[u] + w

    for u, v, w in edges:
        if distances[u] != float('inf'):
            if distances[u] + w < distances[v]:
                return "negative"

    return distances


edges = [
    (0, 1, 4),
    (0, 2, 5),
    (1, 2, -2),
    (2, 3, 3)
]

print(bellman_ford(4, edges, 0))