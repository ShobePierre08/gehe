import math
from functools import lru_cache

def ultimate_stress_test(n):
    """
    Combines partitions, factorials, Fibonacci, and nested recursion
    to heavily stress-test a compiler/interpreter.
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

    def factorial_sum_of_partition(p):
        total = 0
        for number in p:
            total += math.factorial(number) * fib(number)
        return total

    grand_total = 0
    for p in partitions(n):
        inner_sum = factorial_sum_of_partition(p)
        # Nested combinatorial sum
        for i in range(len(p)):
            inner_sum *= math.factorial(p[i] + i)
        grand_total += inner_sum

    return grand_total

# Example usage (start small to see runtime)
n = 10  # WARNING: increasing n > 12 can take a long time
print(f"Ultimate stress test result for {n}: {ultimate_stress_test(n)}")
