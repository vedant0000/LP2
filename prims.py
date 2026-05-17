# Prim's Algorithm using User Input
import heapq

# Prim's Function
def prims(graph, start):
    visited = set()
    mst = []
    pq = [(0, start, None)]
    total_cost = 0

    while pq:
        weight, node, parent = heapq.heappop(pq)
        if node in visited:
            continue

        visited.add(node)
        if parent is not None:
            mst.append((parent, node, weight))
            total_cost += weight

        for neighbor, w in graph[node]:
            if neighbor not in visited:
                heapq.heappush(pq, (w, neighbor, node))

    return mst, total_cost


# Input number of vertices
n = int(input("Enter number of vertices: "))
graph = {}

# Input graph
for i in range(n):
    vertex = input("Enter vertex name: ")
    m = int(input(f"Enter number of neighbors of {vertex}: "))
    neighbors = []

    for j in range(m):
        neigh = input("Enter neighbor: ")
        weight = int(input("Enter weight: "))
        neighbors.append((neigh, weight))

    graph[vertex] = neighbors


# Input starting node
start = input("Enter starting vertex: ")

# Call function
mst, cost = prims(graph, start)

# Output
print("\nMinimum Spanning Tree:\n")

for u, v, w in mst:
    print(u, "-", v, "=", w)

print("\nTotal Cost =", cost)