import heapq

# Function to calculate heuristic value using Manhattan Distance
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# A* Algorithm function
def astar(grid, start, goal):
    rows = len(grid)
    cols = len(grid[0])

    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}

    g_cost = {}
    g_cost[start] = 0

    while open_list:
        current = heapq.heappop(open_list)[1]

        if current == goal:
            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()
            return path

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        for direction in directions:
            neighbor = (
                current[0] + direction[0],
                current[1] + direction[1]
            )

            row = neighbor[0]
            col = neighbor[1]

            if row < 0 or row >= rows or col < 0 or col >= cols:
                continue

            if grid[row][col] == "#":
                continue

            new_g_cost = g_cost[current] + 1

            if neighbor not in g_cost or new_g_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_g_cost
                f_cost = new_g_cost + heuristic(neighbor, goal)
                heapq.heappush(open_list, (f_cost, neighbor))
                came_from[neighbor] = current

    return None

# Function to display grid with path
def print_grid(grid, path):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if (i, j) in path:
                print("*", end=" ")
            else:
                print(grid[i][j], end=" ")
        print()

# Main Program
grid = [
    ["S", ".", ".", "#", "."],
    [".", "#", ".", "#", "."],
    [".", "#", ".", ".", "."],
    [".", ".", "#", "#", "."],
    ["#", ".", ".", ".", "G"]
]

start = (0, 0)
goal = (4, 4)

path = astar(grid, start, goal)

if path:
    print("Shortest Path:")
    print(path)

    print("\nGrid Path:")
    print_grid(grid, path)
else:
    print("No path found")