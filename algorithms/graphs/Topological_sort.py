from collections import deque

def topological_sort(graph):
    indegree = {v: 0 for v in graph}

    for u in graph:
        for v in graph[u]:
            indegree[v] += 1

    queue = deque()

    for v in graph:
        if indegree[v] == 0:
            queue.append(v)

    result = []

    while queue:
        u = queue.popleft()
        result.append(u)

        for v in graph[u]:
            indegree[v] -= 1

            if indegree[v] == 0:
                queue.append(v)

    if len(result) != len(graph):
        return None

    return result


graph = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}

print(topological_sort(graph))