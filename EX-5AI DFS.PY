
graph = {
    1: [2, 3],
    2: [5, 6],
    3: [7, 4],
    4: [8],
    5: [],
    6: [],
    7: [9, 8],
    8: [],
    9: []
}

def DFS(node, visited):
    if node not in visited:
        visited.append(node)

        for neighbour in graph[node]:
            DFS(neighbour, visited)

visited = []

DFS(1, visited)

print("DFS Traversal:", visited)
