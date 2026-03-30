class Graph:
    def __init__(self):
        self.adj = {}

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self,  u, v):
        self.add_vertex(u)
        self.add_vertex(v)

        self.adj[v].append(u)
        self.adj[u].append(v)


    def print(self):
        for vertex in self.adj:
            print(f"{vertex} --> {self.adj[vertex]}\n")



if __name__ == "__main__":
    g = Graph()

    edges = [
        (1, 2),
        (2, 3),
        (1, 4),
        (4, 3),
        (2, 4),
        (4, 5),
        (3, 5)
    ]

    for u, v in edges:
        g.add_edge(u, v)

    g.print()

