class Graph:
    def __init__(self, vertex):
        self.mat = [[0]*vertex for _ in range(vertex)]
        self.size = vertex

    def add_edge(self, src, dest):
        if(0<= src < self.size and 0<= dest < self.size):
            self.mat[src] [dest] = 1
            self.mat[dest][src] = 1
        else:
            print("Invalid Edge")

    def print(self):
        for row in self.mat:
            print(' '.join(map(str,row)))

    def dfs(self, u):
        visited = [False] * self.size
        stack = [u]
        ans = []

        while stack:
            v = stack.pop()
            if visited[v] == False:
                ans.append(v)
                visited[v] = True

            for i in range(self.size- 1, -1, -1):
                if self.mat[v][i] == 1 and visited[i] == False:
                    stack.append(i)
        print(" --> ".join(map(str, ans)))

g = Graph(6)
g.add_edge(0,1)
g.add_edge(0,2)
g.add_edge(2,3)
g.add_edge(2,4)
g.add_edge(3,5)
g.add_edge(4,5)

g.print()
g.dfs(0)