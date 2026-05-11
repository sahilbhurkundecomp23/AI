# Kruskal's Minimum Spanning Tree Algorithm

class Graph:
    def __init__(self, vertices):
        self.vertices = vertices
        self.edges = []

    def add_edge(self, u, v, weight):
        self.edges.append([u, v, weight])

    def find_parent(self, parent, vertex):
        if parent[vertex] == vertex:
            return vertex
        return self.find_parent(parent, parent[vertex])

    def union(self, parent, rank, x, y):
        x_root = self.find_parent(parent, x)
        y_root = self.find_parent(parent, y)

        if rank[x_root] < rank[y_root]:
            parent[x_root] = y_root
        elif rank[x_root] > rank[y_root]:
            parent[y_root] = x_root
        else:
            parent[y_root] = x_root
            rank[x_root] += 1

    def kruskal_algorithm(self):
        result = []
        total_cost = 0

        self.edges = sorted(self.edges, key=lambda item: item[2])

        parent = {}
        rank = {}

        for vertex in self.vertices:
            parent[vertex] = vertex
            rank[vertex] = 0

        for edge in self.edges:
            u, v, weight = edge

            x = self.find_parent(parent, u)
            y = self.find_parent(parent, v)

            if x != y:
                result.append(edge)
                total_cost += weight
                self.union(parent, rank, x, y)

        print("Edges in Minimum Spanning Tree:")
        for u, v, weight in result:
            print(u, "-", v, ":", weight)

        print("Total Minimum Cost:", total_cost)


# Main Program
vertices = ["A", "B", "C", "D", "E"]

graph = Graph(vertices)

graph.add_edge("A", "B", 2)
graph.add_edge("A", "D", 6)
graph.add_edge("B", "C", 3)
graph.add_edge("B", "D", 8)
graph.add_edge("B", "E", 5)
graph.add_edge("C", "E", 7)
graph.add_edge("D", "E", 9)

graph.kruskal_algorithm()