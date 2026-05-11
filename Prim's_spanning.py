# Prim's Minimum Spanning Tree Algorithm

INF = 9999999

def prims_algorithm(graph, vertices):
    selected = [False] * vertices
    selected[0] = True

    edges = 0
    total_cost = 0

    print("Edge : Weight")

    while edges < vertices - 1:
        minimum = INF
        x = 0
        y = 0

        for i in range(vertices):
            if selected[i]:
                for j in range(vertices):
                    if not selected[j] and graph[i][j]:
                        if minimum > graph[i][j]:
                            minimum = graph[i][j]
                            x = i
                            y = j

        print(chr(x + 65), "-", chr(y + 65), ":", graph[x][y])

        total_cost += graph[x][y]
        selected[y] = True
        edges += 1

    print("Total Minimum Cost:", total_cost)


# Main Program
graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

vertices = 5

prims_algorithm(graph, vertices)