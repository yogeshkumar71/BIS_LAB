
import random

# Fitness function
def fitness(x):
    return x * (10 - x)

n = 20
iterations = 50
head_length = 4
tail_length = head_length + 1
mutation_rate = 0.2

functions = ['+', '-', '*']
terminals = [1.0, 2.0, 3.0, 4.0, 5.0]

# Create gene
def create_gene():
    head = [
        random.choice(functions + terminals)
        for _ in range(head_length)
    ]

    tail = [
        random.choice(terminals)
        for _ in range(tail_length)
    ]

    return head + tail

# Express gene
def express_gene(gene):
    idx = 1

    def evaluate(node):
        nonlocal idx

        if isinstance(node, float):
            return node

        left = gene[idx]
        right = gene[idx + 1]
        idx += 2

        l_val = evaluate(left)
        r_val = evaluate(right)

        if node == '+':
            return l_val + r_val
        elif node == '-':
            return l_val - r_val
        elif node == '*':
            return l_val * r_val

    val = evaluate(gene[0])

    return max(0, min(10, val))

# Initialize population
population = [create_gene() for _ in range(n)]

# GEA algorithm
for _ in range(iterations):

    # Selection
    population.sort(
        key=lambda g: fitness(express_gene(g)),
        reverse=True
    )

    new_population = population[:2]

    while len(new_population) < n:

        p1, p2 = random.sample(population[:10], 2)

        # Crossover
        point = random.randint(1, len(p1) - 1)
        child = p1[:point] + p2[point:]

        # Mutation
        for i in range(len(child)):
            if random.random() < mutation_rate:

                if i < head_length:
                    child[i] = random.choice(functions + terminals)
                else:
                    child[i] = random.choice(terminals)

        new_population.append(child)

    population = new_population

# Find best gene
best = max(
    population,
    key=lambda g: fitness(express_gene(g))
)

best_x = express_gene(best)

print("Best Gene:", best)
print("Best Solution:", best_x)
print("Maximum Fitness:", fitness(best_x))
