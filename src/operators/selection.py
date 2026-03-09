import random


def roulette_select(population: list, fitnesses: list) -> list:
    total = sum(fitnesses)
    pick  = random.uniform(0, total)
    accumulated = 0.0
    for chromosome, f in zip(population, fitnesses):
        accumulated += f
        if accumulated >= pick:
            return chromosome
    return population[-1]
