# Graph Coloring using Branch and Bound

def is_safe(graph, colors, vertex, color):
    for neighbor in graph[vertex]:
        if colors[neighbor] == color:
            return False
    return True


def branch_bound_coloring(graph, max_colors):
    n = len(graph)

    for color_count in range(1, max_colors + 1):
        color_list = list(range(1, color_count + 1))
        colors = [0] * n

        if solve(graph, color_list, colors, 0):
            return colors, color_count

    return None, 0


def solve(graph, color_list, colors, vertex):
    if vertex == len(graph):
        return True

    for color in color_list:
        if is_safe(graph, colors, vertex, color):
            colors[vertex] = color

            if solve(graph, color_list, colors, vertex + 1):
                return True

            colors[vertex] = 0

    return False


# Main Program
graph = {
    0: [1, 2],
    1: [0, 2, 3],
    2: [0, 1, 3],
    3: [1, 2]
}

colors, minimum_colors = branch_bound_coloring(graph, 4)

if colors:
    print("Solution using Branch and Bound:")
    print("Minimum colors required:", minimum_colors)

    for vertex in graph:
        print("Vertex", vertex, "= Color", colors[vertex])
else:
    print("No solution exists")