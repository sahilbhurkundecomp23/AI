# Graph Coloring using Backtracking

def is_safe(graph, colors, vertex, color):
    for neighbor in graph[vertex]:
        if colors[neighbor] == color:
            return False
    return True


def graph_coloring_backtracking(graph, color_list, colors, vertex):
    if vertex == len(graph):
        return True

    for color in color_list:
        if is_safe(graph, colors, vertex, color):
            colors[vertex] = color

            if graph_coloring_backtracking(graph, color_list, colors, vertex + 1):
                return True

            colors[vertex] = None

    return False


# Main Program
graph = {
    0: [1, 2],
    1: [0, 2, 3],
    2: [0, 1, 3],
    3: [1, 2]
}

color_list = ["Red", "Green", "Blue"]
colors = [None] * len(graph)

if graph_coloring_backtracking(graph, color_list, colors, 0):
    print("Solution using Backtracking:")
    for vertex in graph:
        print("Vertex", vertex, "=", colors[vertex])
else:
    print("No solution exists")