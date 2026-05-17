from collections import deque

graph = {}

n = int(input("Enter number of vertices: "))

for i in range(n):
    vertex = input("Enter vertex name: ")
    neighbors = input(f"Enter neighbors of {vertex} separated by space: ").split()
    graph[vertex] = neighbors

# DFS Function
def dfs(node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor, visited)

# BFS Function
def bfs(start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

print("!=== MENU ===!")
print("1. BFS")
print("2. DFS")
ch = int(input("Enter your choice: "))

match ch:
    case 1:
        start = input("\nEnter starting node: ")
        print("\n\nBFS Traversal:")
        bfs(start)

    case 2:
        start = input("\nEnter starting node: ")
        print("\nDFS Traversal:")
        dfs(start, set())