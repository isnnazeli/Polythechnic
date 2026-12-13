from collections import deque

def BFS(capacity, source, sink, parent):
    n = len(capacity)
    visited = [False] * n
    queue = deque([source])

    visited[source] = True

    while queue:
        u = queue.popleft()

        for v in range(n):
            if not visited[v] and capacity[u][v] > 0:
                visited[v] = True
                parent[v] = u
                queue.append(v)

                if v == sink:
                    return True

    return False


def max_flow(capacity, source, sink):
    capacity = [row[:] for row in capacity]
    n = len(capacity)
    parent = [-1] * n
    flow = 0

    while BFS(capacity, source, sink, parent):
        path_flow = float('inf')
        v = sink

        while v != source:
            u = parent[v]
            path_flow = min(path_flow, capacity[u][v])
            v = u

        v = sink

        while v != source:
            u = parent[v]
            capacity[u][v] -= path_flow
            capacity[v][u] += path_flow
            v = u

        flow += path_flow

    return flow


capacity = [
    [0, 4, 3, 0],
    [0, 0, 2, 3],
    [0, 0, 0, 4],
    [0, 0, 0, 0]
]

print(max_flow(capacity, 0, 3)) 