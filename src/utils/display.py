def print_population(
    population:   list,
    fitness_fn,
    weight_fn=None,
    label:  str = "GENERATION 0",
    names:  list[str] | None = None,
) -> None:
    fitnesses = [fitness_fn(c) for c in population]
    best_idx  = fitnesses.index(max(fitnesses))

    print(f"\n{'-' * 70}")
    print(f"  {label}")
    print(f"{'-' * 70}")

    if names:
        initials = ", ".join(n[0].upper() for n in names)
        header = f"ID    Cromosoma [{initials}]   Fitness   Peso (lbs)"
    else:
        header = "ID    Cromosoma   Fitness   Peso (lbs)"
    
    print(header)

    for i, (c, f) in enumerate(zip(population, fitnesses)):
        weight_str = f"{weight_fn(c):.1f}" if weight_fn else ""
        c_str = str(c)
        chrom_header_len = len(f"Cromosoma [{initials}]") if names else 20
        print(f"{i+1:<5} {c_str:<{chrom_header_len}}   {f:<9.1f} {weight_str}")

    print(f"\n  Best -> {str(population[best_idx])}  (fitness={max(fitnesses):.1f})")


def print_solution(
    chromosome:  list,
    fitness_fn,
    weight_fn=None,
    capacity:    float | None = None,
    names:       list[str] | None = None,
    unit_prices: list | None = None,
    unit_weights: list | None = None,
) -> None:
    print(f"\n{'=' * 60}")
    print("  BEST SOLUTION FOUND")
    print(f"{'=' * 60}")

    for i, qty in enumerate(chromosome):
        if qty == 0:
            continue
        name  = names[i] if names else f"Gene {i}"
        price = f"  ->  {qty * unit_prices[i]:>4} galleons" if unit_prices else ""
        weight = f"  ({qty * unit_weights[i]:.1f} lbs)" if unit_weights else ""
        print(f"  {name:<22} x{qty:>2}{price}{weight}")

    print(f"{'-' * 60}")
    if weight_fn and capacity:
        print(f"  Total weight : {weight_fn(chromosome):.1f} / {capacity} lbs")
    print(f"  Total profit : {fitness_fn(chromosome):.0f} galleons")
    print(f"{'=' * 60}")


def _format(chromosome: list, names: list[str] | None) -> str:
    if names:
        parts = [f"{names[i].split()[0]}:{q}" for i, q in enumerate(chromosome) if q > 0]
    else:
        parts = [str(g) for g in chromosome]
    return ", ".join(parts)
