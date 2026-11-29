class Solution:
    # Sort nodes and greedily jump to the farthest reachable value
    # Use binary lifting to answer each shortest-path query
    # Time O(nlogn + qlogn)
    # Space O(nlogn)
    def pathExistenceQueries(
        self, n: int, nums: list[int], maxDiff: int, queries: list[list[int]]
    ) -> list[int]:
        ordered_nodes = sorted((value, index) for index, value in enumerate(nums))
        sorted_values = [value for value, _ in ordered_nodes]
        sorted_position = [0] * n

        for position, (_, node) in enumerate(ordered_nodes):
            sorted_position[node] = position

        # A gap larger than maxDiff separates disconnected components
        component = [0] * n
        for position in range(1, n):
            component[position] = component[position - 1]
            if sorted_values[position] - sorted_values[position - 1] > maxDiff:
                component[position] += 1

        # Find the farthest node reachable from each sorted position
        next_position = [0] * n
        right = 0
        for left in range(n):
            right = max(right, left)
            while (
                right + 1 < n
                and sorted_values[right + 1] - sorted_values[left] <= maxDiff
            ):
                right += 1
            next_position[left] = right

        # Precompute repeated greedy jumps
        jumps = [next_position]
        for _ in range(1, n.bit_length()):
            previous = jumps[-1]
            jumps.append([previous[previous[position]] for position in range(n)])

        answers = []
        for source, target in queries:
            if source == target:
                answers.append(0)
                continue

            left, right = sorted((sorted_position[source], sorted_position[target]))
            if component[left] != component[right]:
                answers.append(-1)
                continue

            distance = 0
            current = left

            # Take the largest jumps that stay before the target
            for power in range(len(jumps) - 1, -1, -1):
                destination = jumps[power][current]
                if current < destination < right:
                    current = destination
                    distance += 1 << power

            answers.append(distance + 1)

        return answers

test_cases = [
    [[1, 1], 5, [1, 8, 3, 4, 2], 3, [[0, 3], [2, 4]]],
    [[1, 2, -1, 1], 5, [5, 3, 1, 9, 10], 2, [[0, 1], [0, 2], [2, 3], [4, 3]]],
    [[0, -1, -1], 3, [3, 6, 1], 1, [[0, 0], [0, 1], [1, 2]]],
]
solution = Solution()
for expected, n, nums, maxDiff, queries in test_cases:
    actual = solution.pathExistenceQueries(n, nums, maxDiff, queries)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: n: {n}, nums: {nums}, maxDiff: {maxDiff}, queries: {queries}")

print("Ran all tests")
