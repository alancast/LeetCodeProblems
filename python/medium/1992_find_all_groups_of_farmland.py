class Solution:
    # A group's top-left corner has no farmland above or to its left
    # Scan its bottom and right edges to find the opposite corner
    # Time O(m * n)
    # Space O(1), excluding the answer
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows = len(land)
        cols = len(land[0])
        answer = []

        for row in range(rows):
            for col in range(cols):
                if land[row][col] == 0:
                    continue
                if row > 0 and land[row - 1][col] == 1:
                    continue
                if col > 0 and land[row][col - 1] == 1:
                    continue

                bottom = row
                while bottom + 1 < rows and land[bottom + 1][col] == 1:
                    bottom += 1

                right = col
                while right + 1 < cols and land[row][right + 1] == 1:
                    right += 1

                answer.append([row, col, bottom, right])

        return answer

test_cases = [
    [[[0, 0, 0, 0], [1, 1, 2, 2]], [[1, 0, 0], [0, 1, 1], [0, 1, 1]]],
    [[[0, 0, 1, 1]], [[1, 1], [1, 1]]],
    [[], [[0]]],
]
solution = Solution()
for expected, land in test_cases:
    actual = solution.findFarmland(land)
    if sorted(expected) != sorted(actual):
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: land: {land}")

print("Ran all tests")
