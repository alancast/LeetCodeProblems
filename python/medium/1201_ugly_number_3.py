from math import gcd


class Solution:
    # Count divisible numbers with inclusion-exclusion
    # Binary search for the first number whose count reaches n
    # Time O(log(n * min(a, b, c)))
    # Space O(1)
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lcm_ab = a // gcd(a, b) * b
        lcm_ac = a // gcd(a, c) * c
        lcm_bc = b // gcd(b, c) * c
        lcm_abc = lcm_ab // gcd(lcm_ab, c) * c

        left, right = 1, min(n * min(a, b, c), 2 * 10**9)
        while left < right:
            middle = (left + right) // 2
            # Subtract pairwise overlaps and add back the triple overlap
            count = (
                middle // a
                + middle // b
                + middle // c
                - middle // lcm_ab
                - middle // lcm_ac
                - middle // lcm_bc
                + middle // lcm_abc
            )
            if count >= n:
                right = middle
            else:
                left = middle + 1

        return left

test_cases = [
    [4, 3, 2, 3, 5],
    [6, 4, 2, 3, 4],
    [10, 5, 2, 11, 13],
]
solution = Solution()
for expected, n, a, b, c in test_cases:
    actual = solution.nthUglyNumber(n, a, b, c)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: n: {n}, a: {a}, b: {b}, c: {c}")

print("Ran all tests")
