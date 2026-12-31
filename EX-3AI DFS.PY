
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

def DFS(node, visited):
    if node not in visited:
        visited.append(node)

        for neighbour in graph[node]:
            DFS(neighbour, visited)

visited = []

DFS(0, visited)

print("DFS Traversal:", visited)
