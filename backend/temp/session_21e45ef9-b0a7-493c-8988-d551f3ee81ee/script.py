import math
from functools import lru_cache

def chaos_computation_no_sys(n):
    """
    Heavy computation combining partitions, factorials, Fibonacci,
    and nested loops, without importing sys.
    """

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

    def nested_factorial_fib(p):
        total = 0
        for i, val in enumerate(p):
            temp = math.factorial(val + i)
            temp *= fib(val + i)
            # Nested loop for extra processing
            for j in range(1, val + 1):
                temp += math.factorial(j + i) * fib(j)
            total += temp
        return total

    grand_total = 0
    all_parts = partitions(n)
    # Nested iteration over all partitions (combinatorial explosion)
    for i, part1 in enumerate(all_parts):
        for j, part2 in enumerate(all_parts):
            combined = part1 + part2
            grand_total += nested_factorial_fib(combined)

    return grand_total

# WARNING: n > 5 can already be very slow
n = 5
print(f"Chaos computation result for n={n}: {chaos_computation_no_sys(n)}")
