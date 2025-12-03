import math
from functools import lru_cache
import time

def docker_stress_test(n):
    """
    Heavy computation function optimized for Docker stress testing:
    - Combinatorial explosion
    - Factorials and Fibonacci
    - Timing output
    """

    start_time = time.time()

    @lru_cache(maxsize=None)
    def fib(k):
        if k <= 1:
            return 1
        return fib(k - 1) + fib(k - 2)

    @lru_cache(maxsize=None)
    def partitions(k):
        if k == 0:
            return [()]
        result = []
        for i in range(1, k + 1):
            for p in partitions(k - i):
                if not p or i <= p[0]:
                    result.append((i,) + p)
        return result

    def heavy_nested_calc(p):
        total = 0
        for i, val in enumerate(p):
            temp = math.factorial(val + i)
            temp *= fib(val + i)
            # Extra nested loop to stress CPU
            for j in range(1, val + 1):
                temp += math.factorial(j + i) * fib(j)
            total += temp
        return total

    grand_total = 0
    all_parts = partitions(n)
    # Nested iteration over all partitions (controlled combinatorial explosion)
    for i, part1 in enumerate(all_parts):
        # Optional: skip some iterations to prevent total freeze in Docker
        if i % 2 == 0:
            for j, part2 in enumerate(all_parts):
                combined = part1 + part2
                grand_total += heavy_nested_calc(combined)

    end_time = time.time()
    print(f"Docker stress test complete for n={n}")
    print(f"Elapsed time: {end_time - start_time:.2f} seconds")
    return grand_total

# Example usage
n = 5  # Safe for Docker, increase carefully
result = docker_stress_test(n)
print(f"Result: {result}")
