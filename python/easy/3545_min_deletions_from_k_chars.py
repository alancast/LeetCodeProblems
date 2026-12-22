from collections import Counter


class Solution:
    # Count character frequencies
    # Keep the k characters with the highest frequencies
    # Time O(n + 26log26)
    # Space O(26)
    def minDeletion(self, s: str, k: int) -> int:
        frequencies = sorted(Counter(s).values(), reverse=True)
        return len(s) - sum(frequencies[:k])

test_cases = [
    [1, "abc", 2],
    [0, "aabb", 2],
    [2, "yyyzz", 1],
]
solution = Solution()
for expected, s, k in test_cases:
    actual = solution.minDeletion(s, k)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: s: {s}, k: {k}")

print("Ran all tests")
