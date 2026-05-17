import heapq

def dijkstra(n, src, adj):

    # Initialize distances as infinity
    dist = [float('inf')] * n

    dist[src] = 0

    # Priority Queue
    pq = [(0, src)]

    while pq:

        d, node = heapq.heappop(pq)

        # Traverse neighbors
        for neigh, wt in adj[node]:

            if d + wt < dist[neigh]:

                dist[neigh] = d + wt

                heapq.heappush(pq, (d + wt, neigh))

    return dist



n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

adj = [[] for i in range(n)]

print("Enter edges in format: u v w")

for i in range(e):

    u, v, w = map(int, input().split())
    adj[u].append((v, w))
    adj[v].append((u, w))

src = int(input("Enter source vertex: "))

result = dijkstra(n, src, adj)

print("\nShortest Distances:")

for i in range(n):
    print(f"{src} -> {i} = {result[i]}")