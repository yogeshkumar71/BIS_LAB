
import random

# Fitness function
def fitness(x):
    return x * (10 - x)

rows, cols = 4, 5
iterations = 50

# Initialize grid
grid = [
    [random.uniform(0, 10) for _ in range(cols)]
    for _ in range(rows)
]

# Get neighboring cells
def get_neighbors(r, c):
    offsets = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    return [
        grid[(r + dr) % rows][(c + dc) % cols]
        for dr, dc in offsets
    ]

# Parallel Cellular Algorithm
for _ in range(iterations):

    new_grid = [
        [0.0 for _ in range(cols)]
        for _ in range(rows)
    ]

    for r in range(rows):
        for c in range(cols):

            # Find neighbors
            neighbors = get_neighbors(r, c)

            # Select best neighbor
            best_neighbor = max(neighbors, key=fitness)

            # Update cell
            if fitness(best_neighbor) > fitness(grid[r][c]):
                new_grid[r][c] = best_neighbor
            else:
                new_grid[r][c] = grid[r][c]

    # Update entire grid simultaneously
    grid = new_grid

# Find best solution
best = max(
    (cell for row in grid for cell in row),
    key=fitness
)

print("Best Solution:", best)
print("Maximum Fitness:", fitness(best))
