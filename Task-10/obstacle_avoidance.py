
from collections import deque

# Warehouse grid: 0 = free cell, 1 = static obstacle
grid = [
    [0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 0],
    [1, 1, 0, 0, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 0],
    [0, 1, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (6, 6)

# Movement actions
moves = [
    (-1, 0, "UP"),
    (1, 0, "DOWN"),
    (0, -1, "LEFT"),
    (0, 1, "RIGHT")
]

def find_path(blocked_cells):
    """Find a safe path using Breadth-First Search."""

    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        position, path = queue.popleft()

        if position == goal:
            return path

        row, col = position

        for dr, dc, action in moves:
            nr, nc = row + dr, col + dc
            next_position = (nr, nc)

            if (
                0 <= nr < len(grid)
                and 0 <= nc < len(grid[0])
                and grid[nr][nc] == 0
                and next_position not in blocked_cells
                and next_position not in visited
            ):
                visited.add(next_position)
                queue.append(
                    (next_position, path + [next_position])
                )

    return None


def display_grid(path, dynamic_obstacle=None):
    """Display warehouse and robot navigation path."""

    for row in range(len(grid)):
        line = []

        for col in range(len(grid[0])):
            cell = (row, col)

            if cell == start:
                symbol = "R"
            elif cell == goal:
                symbol = "G"
            elif cell == dynamic_obstacle:
                symbol = "D"
            elif grid[row][col] == 1:
                symbol = "X"
            elif path and cell in path:
                symbol = "*"
            else:
                symbol = "."

            line.append(symbol)

        print(" ".join(line))


# Initial route calculation
print("WAREHOUSE ROBOT OBSTACLE AVOIDANCE")
print("----------------------------------")

print("\nInitial warehouse grid:")
initial_path = find_path(set())

if initial_path is None:
    print("No initial route available.")
    raise SystemExit

print("Initial path:", initial_path)
print("Initial travel steps:", len(initial_path) - 1)

display_grid(initial_path)

# Dynamic obstacle suddenly appears
dynamic_obstacle = initial_path[1]

print("\nA dynamic obstacle suddenly appears!")
print("Obstacle position:", dynamic_obstacle)

# Recalculate a safe path
updated_path = find_path({dynamic_obstacle})

print("\nUpdated warehouse grid:")
display_grid(updated_path, dynamic_obstacle)

if updated_path:
    print("\nAlternative safe path found.")
    print("Updated path:", updated_path)
    print("Updated travel steps:", len(updated_path) - 1)
    print("Collision count: 0")
    print("Destination reached successfully.")

    # Illustrative reward calculation
    reward = 100 - (len(updated_path) - 1)
    print("Final reward:", reward)

else:
    print("No safe path available. Robot must wait.")
