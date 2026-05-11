# Dijkstra's Shortest Path Algorithm

INF = 9999999

def dijkstra(graph, source):
    vertices = len(graph)

    visited = [False] * vertices
    distance = [INF] * vertices

    distance[source] = 0

    for _ in range(vertices):
        min_distance = INF
        min_index = -1

        for v in range(vertices):
            if not visited[v] and distance[v] < min_distance:
                min_distance = distance[v]
                min_index = v

        visited[min_index] = True

        for v in range(vertices):
            if graph[min_index][v] > 0 and not visited[v]:
                new_distance = distance[min_index] + graph[min_index][v]

                if new_distance < distance[v]:
                    distance[v] = new_distance

    print("Shortest distance from source vertex", chr(source + 65))
    for i in range(vertices):
        print(chr(source + 65), "to", chr(i + 65), "=", distance[i])


# Main Program
graph = [
    [0, 4, 2, 0, 0],
    [4, 0, 1, 5, 0],
    [2, 1, 0, 8, 10],
    [0, 5, 8, 0, 2],
    [0, 0, 10, 2, 0]
]

source = 0

dijkstra(graph, source)