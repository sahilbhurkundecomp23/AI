# Program to implement DFS and BFS on an undirected graph

from collections import deque

# Function to add an edge in an undirected graph
def add_edge(graph, u, v):
    graph[u].append(v)
    graph[v].append(u)

# Recursive DFS function
def dfs(graph, vertex, visited):
    visited.add(vertex)
    print(vertex, end=" ")

    for neighbour in graph[vertex]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)

# BFS function
def bfs(graph, start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

# Main program
graph = {
    0: [],
    1: [],
    2: [],
    3: [],
    4: [],
    5: []
}

add_edge(graph, 0, 1)
add_edge(graph, 0, 2)
add_edge(graph, 1, 3)
add_edge(graph, 1, 4)
add_edge(graph, 2, 5)

print("Graph:", graph)

print("\nDFS Traversal:")
visited = set()
dfs(graph, 0, visited)

print("\n\nBFS Traversal:")
bfs(graph, 0)