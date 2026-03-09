"""
Practice 1 - Genetic Algorithms
Knapsack problem: maximize profit for Weasleys' Wizard Wheezes products.
"""
import sys
from pathlib import Path
from functools import partial

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from problems.knapsack import (
    PRODUCTS, PRICES, WEIGHTS,
    KNAPSACK_CAPACITY, MAX_PER_PRODUCT,
    random_chromosome, fitness, total_weight, repair,
)
from operators.selection  import roulette_select
from operators.crossover  import uniform_crossover
from operators.mutation   import uniform_mutation
from algorithms.genetic   import run_ga
from utils.display        import print_population, print_solution

POP_SIZE      = 10
N_GENERATIONS = 50
P_CROSSOVER   = 0.85
P_MUTATION    = 0.10

# partial permite que el algoritmo llame a cada función con solo
# (population, fitnesses) o (parent1, parent2) sin conocer los parámetros internos
crossover_fn = partial(uniform_crossover, p_crossover=P_CROSSOVER)
mutate_fn    = partial(uniform_mutation,  p_mutation=P_MUTATION,
                       gene_min=0, gene_max=MAX_PER_PRODUCT)

population = [repair(random_chromosome()) for _ in range(POP_SIZE)]

NAMES = [p["name"] for p in PRODUCTS]

print_population(
    population, fitness, total_weight,
    label="GENERATION 0  -  Initial population",
    names=NAMES,
)

best_chromosome, best_value = run_ga(
    population    = population,
    fitness_fn    = fitness,
    select_fn     = roulette_select,
    crossover_fn  = crossover_fn,
    mutate_fn     = mutate_fn,
    repair_fn     = repair,
    n_generations = N_GENERATIONS,
    weight_fn     = total_weight,
    names         = NAMES,
)

print_solution(
    best_chromosome, fitness, total_weight,
    capacity=KNAPSACK_CAPACITY,
    names=NAMES,
    unit_prices=PRICES,
    unit_weights=WEIGHTS,
)
