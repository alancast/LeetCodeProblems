from collections import defaultdict


class Solution:
    # Build a directed graph where each pair is an edge
    # Start at the node with one extra outgoing edge, or any node
    # Use Hierholzer's algorithm to find an Eulerian trail
    # Time O(n)
    # Space O(n)
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adjacency = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        # Store outgoing edges and count each node's degree
        for start, end in pairs:
            adjacency[start].append(end)
            out_degree[start] += 1
            in_degree[end] += 1

        # Eulerian trail starts here when the graph has open degrees
        start = pairs[0][0]
        for node in out_degree:
            if out_degree[node] == in_degree[node] + 1:
                start = node
                break

        stack = [start]
        trail = []

        # Walk edges, backtracking to form the Eulerian trail
        while stack:
            node = stack[-1]
            if adjacency[node]:
                stack.append(adjacency[node].pop())
            else:
                trail.append(stack.pop())

        # Reverse the visited nodes and turn them back into pairs
        trail.reverse()
        return [[trail[i], trail[i + 1]] for i in range(len(trail) - 1)]

test_cases = [
    [[[11, 9], [9, 4], [4, 5], [5, 1]], [[5, 1], [4, 5], [11, 9], [9, 4]]],
    [[[1, 3], [3, 2], [2, 1]], [[1, 3], [3, 2], [2, 1]]],
    [[[1, 2], [2, 1], [1, 3]], [[1, 2], [1, 3], [2, 1]]],
]
solution = Solution()
for expected, pairs in test_cases:
    actual = solution.validArrangement(pairs)
    chain_valid = all(actual[i - 1][1] == actual[i][0] for i in range(1, len(actual)))
    pairs_valid = sorted(actual) == sorted(expected)
    if not chain_valid or not pairs_valid:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: pairs: {pairs}")

print("Ran all tests")
