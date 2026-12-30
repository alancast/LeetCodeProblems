from collections import Counter


class Solution:
    # Count each string, then preserve the original order while selecting
    # Time O(n)
    # Space O(n)
    def kthDistinct(self, arr: list[str], k: int) -> str:
        frequencies = Counter(arr)

        for word in arr:
            if frequencies[word] == 1:
                k -= 1
                if k == 0:
                    return word

        return ""

test_cases = [
    ["a", ["d", "b", "c", "b", "c", "a"], 2],
    ["aaa", ["aaa", "aa", "a"], 1],
    ["", ["a", "b", "a"], 3],
]
solution = Solution()
for expected, arr, k in test_cases:
    actual = solution.kthDistinct(arr, k)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: arr: {arr}, k: {k}")

print("Ran all tests")
