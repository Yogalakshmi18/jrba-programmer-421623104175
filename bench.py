
"""Benchmark list, binary search, and set lookups."""

import random
import time

from algorithms import binary_search


def measure_lookup(data, targets, method):
    values = set(data) if method == "set" else None
    start_time = time.perf_counter()

    if method == "list":
        for target in targets:
            target in data

    elif method == "binary":
        for target in targets:
            binary_search(data, target)

    elif method == "set":
        values = set(data)
        for target in targets:
            target in values

    end_time = time.perf_counter()
    return end_time - start_time


def main():
    sizes = [1000, 10000, 100000, 1000000]
    number_of_lookups = 500

    print("Lookup Benchmark (500 random lookups)")
    print("-" * 65)
    print(f"{'N':>10} {'List (s)':>15} {'Binary (s)':>15} {'Set (s)':>15}")
    print("-" * 65)

    random.seed(42)

    for n in sizes:
        data = list(range(n))
        targets = [random.randrange(n) for _ in range(number_of_lookups)]

        list_time = measure_lookup(data, targets, "list")
        binary_time = measure_lookup(data, targets, "binary")
        set_time = measure_lookup(data, targets, "set")

        print(
            f"{n:>10} "
            f"{list_time:>15.6f} "
            f"{binary_time:>15.6f} "
            f"{set_time:>15.6f}"
        )


if __name__ == "__main__":
    main()
