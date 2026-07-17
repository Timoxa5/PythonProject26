from collections import deque

class Graph:
    def __init__(self):
        self.graph = {}

    def add_vertex(self, name):
        if name not in self.graph:
            self.graph[name] = []

    def add_edge(self, a, b):
        self.add_vertex(a)
        self.add_vertex(b)
        self.graph[a].append(b)
        self.graph[b].append(a)

    def bfs(self, start):
        q = deque([start])
        used = {start}
        dist = {start: 0}
        ans = []

        while q:
            v = q.popleft()

            for to in self.graph[v]:
                if to not in used:
                    used.add(to)
                    dist[to] = dist[v] + 1

                    if dist[to] <= 2:
                        ans.append(to)
                        q.append(to)

        return ans

g = Graph()

g.add_edge("Анна", "Богдан")
g.add_edge("Анна", "Віктор")
g.add_edge("Богдан", "Дмитро")
g.add_edge("Віктор", "Олена")
g.add_edge("Дмитро", "Ірина")

print(g.bfs("Анна"))