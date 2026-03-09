import random

PRODUCTS = [
    {"name": "Decoy Detonators", "weight": 4.0, "price": 10},
    {"name": "Love Potion",      "weight": 2.0, "price": 8},
    {"name": "Extendable Ears",  "weight": 5.0, "price": 12},
    {"name": "Skiving Snackbox", "weight": 5.0, "price": 6},
    {"name": "Fever Fudge",      "weight": 2.0, "price": 3},
    {"name": "Puking Pastilles", "weight": 1.5, "price": 2},
    {"name": "Nosebleed Nougat", "weight": 1.0, "price": 2},
]

WEIGHTS  = [p["weight"] for p in PRODUCTS]
PRICES   = [p["price"]  for p in PRODUCTS]
N_GENES  = len(PRODUCTS)

KNAPSACK_CAPACITY = 30.0
MAX_PER_PRODUCT   = 10

_IDX_LOVE_POTION      = 1
_IDX_SKIVING_SNACKBOX = 3
_MIN_LOVE_POTION      = 3
_MIN_SKIVING_SNACKBOX = 2

# ratio precio/peso ordenado de menor a mayor
_RATIO_PRIORITY = sorted(range(N_GENES), key=lambda i: PRICES[i] / WEIGHTS[i])


def random_chromosome() -> list[int]:
    return [int(random.uniform(0, MAX_PER_PRODUCT + 1)) for _ in range(N_GENES)]


def fitness(chromosome: list[int]) -> float:
    return sum(chromosome[i] * PRICES[i] for i in range(N_GENES))


def total_weight(chromosome: list[int]) -> float:
    return sum(chromosome[i] * WEIGHTS[i] for i in range(N_GENES))


def repair(chromosome: list[int]) -> list[int]:
    c = chromosome[:]

    c[_IDX_LOVE_POTION]      = max(c[_IDX_LOVE_POTION],      _MIN_LOVE_POTION)
    c[_IDX_SKIVING_SNACKBOX] = max(c[_IDX_SKIVING_SNACKBOX], _MIN_SKIVING_SNACKBOX)
    c = [min(v, MAX_PER_PRODUCT) for v in c]

    while total_weight(c) > KNAPSACK_CAPACITY:
        for idx in _RATIO_PRIORITY:
            floor = 0
            if idx == _IDX_LOVE_POTION:
                floor = _MIN_LOVE_POTION
            if idx == _IDX_SKIVING_SNACKBOX:
                floor = _MIN_SKIVING_SNACKBOX
            if c[idx] > floor:
                c[idx] -= 1
                break

    return c
