
import random
import math

random.seed(10)

# Fitness function
def fitness(x):
    return x * x

n = 25
iterations = 100
pa = 0.25
beta = 1.5

# Calculate sigma for Levy flight
sigma = (
    math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
    (math.gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2))
) ** (1 / beta)

# Initialize nests
nests = [random.uniform(-10, 10) for _ in range(n)]

best = min(nests, key=fitness)

# Cuckoo Search algorithm
for _ in range(iterations):

    for i in range(n):

        # Levy flight
        u = random.gauss(0, sigma)
        v = random.gauss(0, 1)

        step = u / (abs(v) ** (1 / beta))

        candidate = nests[i] + 0.1 * step
        candidate = max(-10, min(10, candidate))

        # Update nest if candidate is better
        if fitness(candidate) < fitness(nests[i]):
            nests[i] = candidate

    # Rank nests
    ranked = sorted(
        range(n),
        key=lambda i: fitness(nests[i]),
        reverse=True
    )

    # Abandon worst nests
    for i in ranked[:int(pa * n)]:
        nests[i] = random.uniform(-10, 10)

    # Update best solution
    current = min(nests, key=fitness)

    if fitness(current) < fitness(best):
        best = current

# Final result
print("Best Solution:", best)
print("Minimum Fitness:", fitness(best))
