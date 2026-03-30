from collections import deque

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.adj = [[] for _ in range(vertices)]

    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)  # Remove this line if graph is directed

    def bfs_shortest_path(self, start, end):
        visited = [False] * self.V
        parent = [-1] * self.V
        
        queue = deque()
        queue.append(start)
        visited[start] = True

        while queue:
            node = queue.popleft()

            if node == end:
                break

            for neighbor in self.adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    parent[neighbor] = node
                    queue.append(neighbor)

        # Reconstruct shortest path
        path = []
        cur = end
        while cur != -1:
            path.append(cur)
            cur = parent[cur]

        path.reverse()

        if path[0] == start:
            return path
        else:
            return []   # No path found


# Driver Code
if __name__ == "__main__":
    g = Graph(6)

    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)
    g.add_edge(2, 4)
    g.add_edge(3, 5)
    g.add_edge(4, 5)

    start = 0
    end = 5

    path = g.bfs_shortest_path(start, end)

    if path:
        print("Shortest Path:", " -> ".join(map(str, path)))
    else:
        print("No path found")