# AI-assisted (ChatGPT)
import random
import time
from algorithms import binary_search


def benchmark():
    rng = random.Random(42)

    print(f"{'Size':>10} {'List (ms)':>15} "
          f"{'Binary (ms)':>15} {'Set (ms)':>15}")

    for n in [1000, 10000, 100000, 1000000]:
        items = list(range(n))
        item_set = set(items)
        targets = [rng.randrange(0, 2 * n) for _ in range(500)]

        # Measure list lookup
        start = time.perf_counter()
        list_hits = [x in items for x in targets]
        list_ms = (time.perf_counter() - start) * 1000

        # Measure binary search
        start = time.perf_counter()
        binary_hits = [binary_search(items, x) != -1 for x in targets]
        binary_ms = (time.perf_counter() - start) * 1000

        # Measure set lookup
        start = time.perf_counter()
        set_hits = [x in item_set for x in targets]
        set_ms = (time.perf_counter() - start) * 1000

        # Verify all three results
        assert list_hits == binary_hits == set_hits, "Results mismatch"

        # Print the formatted timing row
        print(f"{n:>10} {list_ms:>15.4f} "
              f"{binary_ms:>15.4f} {set_ms:>15.4f}")


if __name__ == "__main__":
    benchmark()