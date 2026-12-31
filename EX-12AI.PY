
import heapq

graph = {
    '8': [('A', 1), ('G', 12)],
    'A': [('B', 3), ('C', 5)],
    'B': [('D', 3)],
    'C': [('D', 4), ('G', 2)],
    'D': [('G', 3)],
    'G': []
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

UCS('8', 'G')
