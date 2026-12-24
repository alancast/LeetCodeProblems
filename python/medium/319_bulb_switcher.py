from math import isqrt


class Solution:
    # Only perfect-square bulb positions have an odd number of divisors
    # Count the perfect squares from 1 through n
    # Time O(1)
    # Space O(1)
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)

test_cases = [
    [1, 3],
    [0, 0],
    [1, 1],
]
solution = Solution()
for expected, n in test_cases:
    actual = solution.bulbSwitch(n)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: n: {n}")

print("Ran all tests")
