class Solution:
    # Check matching positions from the outside toward the center
    # The first matching pair gives the smallest valid index
    # Time O(n)
    # Space O(1)
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i

        return -1

test_cases = [
    [1, "abcacbd"],
    [1, "abc"],
    [-1, "abcdab"],
]
solution = Solution()
for expected, s in test_cases:
    actual = solution.firstMatchingIndex(s)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: s: {s}")

print("Ran all tests")
