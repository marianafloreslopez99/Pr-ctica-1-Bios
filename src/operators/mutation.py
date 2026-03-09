import random


def uniform_mutation(chromosome: list, p_mutation: float, gene_min: int, gene_max: int) -> list:
    c = chromosome[:]
    for i in range(len(c)):
        if random.uniform(0, 1) < p_mutation:
            c[i] = int(random.uniform(gene_min, gene_max + 1))
    return c
