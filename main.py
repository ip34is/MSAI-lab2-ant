import random

ALPHA = 1.0
BETA = 2.0
RHO = 0.5
Q = 100
NUM_ANTS = 5
ITERATIONS = 50

distances = [
    [0, 10, 14, 15, 20],
    [10, 0, 35, 25, 18],
    [14, 35, 0, 30, 15],
    [15, 25, 30, 0, 10],
    [20, 18, 15, 10, 0]
]

num_cities = len(distances)
pheromones = [[0.1 for _ in range(num_cities)] for _ in range(num_cities)]


def solve_tsp():
    best_path = None
    best_length = float('inf')

    for iteration in range(ITERATIONS):
        all_paths = []

        for ant in range(NUM_ANTS):
            path = build_path()
            length = calculate_length(path)
            all_paths.append((path, length))

            if length < best_length:
                best_length = length
                best_path = path

        evaporate_pheromones()
        for path, length in all_paths:
            update_pheromones(path, length)

    print(f"Найкращий шлях: {best_path}")
    print(f"Довжина шляху: {best_length}")


def build_path():
    start_city = random.randint(0, num_cities - 1)
    path = [start_city]
    tabu_list = {start_city}  # Список відвіданих міст

    while len(path) < num_cities:
        current_city = path[-1]
        next_city = select_next_city(current_city, tabu_list)
        path.append(next_city)
        tabu_list.add(next_city)

    return path


def select_next_city(current, tabu):
    probabilities = []
    total = 0

    for city in range(num_cities):
        if city not in tabu:
            tau = pheromones[current][city] ** ALPHA
            eta = (1.0 / distances[current][city]) ** BETA
            prob = tau * eta
            probabilities.append((city, prob))
            total += prob

    pick = random.uniform(0, total)
    current_sum = 0
    for city, prob in probabilities:
        current_sum += prob
        if current_sum >= pick:
            return city


def evaporate_pheromones():
    for i in range(num_cities):
        for j in range(num_cities):
            pheromones[i][j] *= (1 - RHO)


def update_pheromones(path, length):
    d_tau = Q / length
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        pheromones[u][v] += d_tau
        pheromones[v][u] += d_tau


def calculate_length(path):
    length = 0
    for i in range(len(path) - 1):
        length += distances[path[i]][path[i + 1]]
    length += distances[path[-1]][path[0]]  # Повернення в початок
    return length


solve_tsp()