class Solution:
    # Track the best score and number of best paths reaching each cell
    # Each cell can be reached from above, the left, or diagonally above-left
    # Time O(n^2)
    # Space O(n^2)
    def pathsWithMaxScore(self, board: list[str]) -> list[int]:
        n = len(board)
        mod = 10**9 + 7
        best_score = [[-1] * n for _ in range(n)]
        path_count = [[0] * n for _ in range(n)]
        best_score[0][0] = 0
        path_count[0][0] = 1

        # Build path results from E toward S
        for row in range(n):
            for col in range(n):
                if (row == 0 and col == 0) or board[row][col] == "X":
                    continue

                previous_score = -1
                ways = 0

                # Check the three cells that can move into this one
                for previous_row, previous_col in (
                    (row - 1, col),
                    (row, col - 1),
                    (row - 1, col - 1),
                ):
                    if previous_row < 0 or previous_col < 0:
                        continue

                    score = best_score[previous_row][previous_col]
                    if score > previous_score:
                        previous_score = score
                        ways = path_count[previous_row][previous_col]
                    elif score == previous_score and score >= 0:
                        ways = (ways + path_count[previous_row][previous_col]) % mod

                if previous_score < 0:
                    continue

                cell_score = int(board[row][col]) if board[row][col].isdigit() else 0
                best_score[row][col] = previous_score + cell_score
                path_count[row][col] = ways

        if best_score[n - 1][n - 1] < 0:
            return [0, 0]

        return [best_score[n - 1][n - 1], path_count[n - 1][n - 1]]

test_cases = [
    [[7, 1], ["E23", "2X2", "12S"]],
    [[4, 2], ["E12", "1X1", "21S"]],
    [[0, 0], ["E11", "XXX", "11S"]],
]
solution = Solution()
for expected, board in test_cases:
    actual = solution.pathsWithMaxScore(board)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: board: {board}")

print("Ran all tests")
