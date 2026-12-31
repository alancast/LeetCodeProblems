class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # The center is the only node shared by the first two edges.
        # Time O(1)
        # Space O(1)
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        return edges[0][1]

test_cases = [
    [2, [[1, 2], [2, 3], [4, 2]]],
    [1, [[1, 2], [5, 1], [1, 3], [1, 4]]],
]
solution = Solution()
for expected, edges in test_cases:
    actual = solution.findCenter(edges)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: edges: {edges}")

print("Ran all tests")
