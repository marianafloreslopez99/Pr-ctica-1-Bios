from typing import Callable
from utils.display import print_population

def run_ga(
    population:     list,
    fitness_fn:     Callable[[list], float],
    select_fn:      Callable[[list, list], list],
    crossover_fn:   Callable[[list, list], tuple[list, list]],
    mutate_fn:      Callable[[list], list],
    repair_fn:      Callable[[list], list],
    n_generations:  int,
    weight_fn:      Callable[[list], float] = None,
    names:          list[str] | None = None,
) -> tuple[list, float]:
    best_ever    = None
    best_fitness = -float("inf")

    for gen in range(n_generations):
        fitnesses = [fitness_fn(c) for c in population]

        gen_best_fitness = max(fitnesses)
        if gen_best_fitness > best_fitness:
            best_fitness = gen_best_fitness
            best_ever    = population[fitnesses.index(gen_best_fitness)][:]

        print_population(
            population, 
            fitness_fn, 
            weight_fn=weight_fn, 
            label=f"GENERATION {gen + 1}", 
            names=names
        )

        offspring = []
        while len(offspring) < len(population):
            p1 = select_fn(population, fitnesses)
            p2 = select_fn(population, fitnesses)
            c1, c2 = crossover_fn(p1, p2)
            offspring.append(repair_fn(mutate_fn(c1)))
            offspring.append(repair_fn(mutate_fn(c2)))

        population = _select_survivors(population, offspring[:len(population)], fitness_fn)

    return best_ever, best_fitness


def _select_survivors(parents: list, offspring: list, fitness_fn: Callable) -> list:
    parent_fitnesses    = [fitness_fn(c) for c in parents]
    offspring_fitnesses = [fitness_fn(c) for c in offspring]

    best_parent = parents[parent_fitnesses.index(max(parent_fitnesses))]
    worst_idx   = offspring_fitnesses.index(min(offspring_fitnesses))

    new_pop = offspring[:]
    if fitness_fn(best_parent) > offspring_fitnesses[worst_idx]:
        new_pop[worst_idx] = best_parent

    return new_pop
