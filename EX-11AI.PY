
import heapq

graph = {
    'V1': [('V2', 9), ('V3', 4)],
    'V2': [('V3', 2), ('V4', 7)],
    'V3': [('V5', 6)],
    'V4': [('V3', 1), ('V6', 8)],
    'V5': [('V2', 3), ('V4', 4)],
    'V6': [('V5', 2)]
}

def UCS(start, goal):
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        cost, node, path = heapq.heappop(pq)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            print("Shortest Path:", path)
            print("Minimum Cost:", cost)
            return

        for neighbour, weight in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    pq,
                    (cost + weight, neighbour,
                     path + [neighbour])
                )

    print("Goal not found")

UCS('V1', 'V6')
