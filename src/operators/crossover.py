import random


def uniform_crossover(parent1: list, parent2: list, p_crossover: float) -> tuple[list, list]:
    if random.uniform(0, 1) > p_crossover:
        return parent1[:], parent2[:]

    child1, child2 = [], []
    for g1, g2 in zip(parent1, parent2):
        if random.uniform(0, 1) <= 0.5:
            child1.append(g1); child2.append(g2)
        else:
            child1.append(g2); child2.append(g1)
    return child1, child2


def one_point_crossover(parent1: list, parent2: list, p_crossover: float) -> tuple[list, list]:
    if random.uniform(0, 1) > p_crossover:
        return parent1[:], parent2[:]

    point = random.randint(1, len(parent1) - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2


def two_point_crossover(parent1: list, parent2: list, p_crossover: float) -> tuple[list, list]:
    if random.uniform(0, 1) > p_crossover:
        return parent1[:], parent2[:]

    n = len(parent1)
    p1, p2 = sorted(random.sample(range(1, n), 2))
    child1 = parent1[:p1] + parent2[p1:p2] + parent1[p2:]
    child2 = parent2[:p1] + parent1[p1:p2] + parent2[p2:]
    return child1, child2
