graph = {}
heuristic = {}

# Input number of nodes
n = int(input("Enter number of nodes: "))

# Input graph
for i in range(n):
    node = input("Enter node name: ")
    neighbors = {}

    m = int(input(f"Enter number of neighbors of {node}: "))
    for j in range(m):
        neigh = input("Enter neighbor: ")
        cost = int(input("Enter cost: "))
        neighbors[neigh] = cost

    graph[node] = neighbors

# Input heuristic values
print("\nEnter Heuristic Values:")
for i in range(n):
    node = input("Enter node: ")
    h = int(input("Enter heuristic value: "))
    heuristic[node] = h

# Input start and goal
start = input("\nEnter start node: ")
goal = input("Enter goal node: ")
open_list = [start]

closed_list = []
g = {start: 0}

parent = {start: start}

while open_list:
    current = open_list[0]
    
    # Find node with minimum f(n)
    for node in open_list:
        if g[node] + heuristic[node] < g[current] + heuristic[current]:
            current = node

    # Goal found
    if current == goal:
        path = []

        while parent[current] != current:
            path.append(current)
            current = parent[current]

        path.append(start)
        path.reverse()

        print("\nShortest Path:")
        print(path)
        break

    open_list.remove(current)
    closed_list.append(current)

    # Traverse neighbors
    for neighbor in graph[current]:

        if neighbor not in open_list and neighbor not in closed_list:
            open_list.append(neighbor)
            parent[neighbor] = current
            g[neighbor] = g[current] + graph[current][neighbor]
        else:
            if g[neighbor] > g[current] + graph[current][neighbor]:
                g[neighbor] = g[current] + graph[current][neighbor]
                parent[neighbor] = current
                if neighbor in closed_list:
                    closed_list.remove(neighbor)
                    open_list.append(neighbor)