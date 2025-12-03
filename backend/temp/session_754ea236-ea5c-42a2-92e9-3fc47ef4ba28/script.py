import math
from functools import lru_cache

def complex_partition_sum(n):
    """
    Computes the sum of factorial products of all partitions of n.
    Very computationally intensive for larger n.
    """

    @lru_cache(maxsize=None)
    def partitions(k):
        """Generate all partitions of integer k as tuples."""
        if k == 0:
            return [()]
        result = []
        for i in range(1, k + 1):
            for p in partitions(k - i):
                if not p or i <= p[0]:
                    result.append((i,) + p)
        return result

    total_sum = 0
    for p in partitions(n):
        prod = 1
        for number in p:
            prod *= math.factorial(number)
        total_sum += prod

    return total_sum


# Example usage:
n = 10  # Try bigger numbers to really stress test
print(f"Complex partition sum for {n}: {complex_partition_sum(n)}")
