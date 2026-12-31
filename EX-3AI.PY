
from collections import deque

graph = {
    0: [1],
    1: [8],
    8: [2, 4],
    2: [1],
    4: [5],
    5: [7],
    7: [6],
    6: [4]
}

def BFS(start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

    print("BFS Traversal:", visited)

BFS(0)
