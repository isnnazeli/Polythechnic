import heapq

def dijkstra(graph, start):
    distances = {}

    for node in graph:
        distances[node] = float('inf')

    distances[start] = 0
    queue = [(0, start)]

    while queue:
        dist, u = heapq.heappop(queue)

        if dist > distances[u]:
            continue

        for v, weight in graph[u]:
            new_dist = dist + weight

            if new_dist < distances[v]:
                distances[v] = new_dist
                heapq.heappush(queue, (new_dist, v))

    return distances


graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}

print(dijkstra(graph, 0))