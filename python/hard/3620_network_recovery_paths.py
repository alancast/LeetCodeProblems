from collections import deque


class Solution:
    # Binary search the minimum edge cost and check whether a route fits budget
    # Use topological order to find the cheapest route using eligible edges
    # Time O((n + m)logC)
    # Space O(n + m)
    def findMaxPathScore(
        self, edges: list[list[int]], online: list[bool], k: int
    ) -> int:
        n = len(online)
        adjacency = [[] for _ in range(n)]
        in_degree = [0] * n

        # Build the graph and its in_degrees for a topological ordering
        for start, end, cost in edges:
            adjacency[start].append((end, cost))
            in_degree[end] += 1

        ready = deque(node for node in range(n) if in_degree[node] == 0)
        topological_order = []
        while ready:
            node = ready.popleft()
            topological_order.append(node)
            for neighbor, _ in adjacency[node]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    ready.append(neighbor)

        def can_reach_with_score(minimum_edge_cost: int) -> bool:
            min_cost_to = [float("inf")] * n
            min_cost_to[0] = 0

            for node in topological_order:
                if not online[node] or min_cost_to[node] > k:
                    continue

                for neighbor, edge_cost in adjacency[node]:
                    if online[neighbor] and edge_cost >= minimum_edge_cost:
                        min_cost_to[neighbor] = min(
                            min_cost_to[neighbor],
                            min_cost_to[node] + edge_cost,
                        )

            return min_cost_to[n - 1] <= k

        if not can_reach_with_score(0):
            return -1

        left = 0
        right = max((cost for _, _, cost in edges), default=0)

        # Keep the largest edge-cost threshold that still permits a valid route
        while left < right:
            middle = (left + right + 1) // 2
            if can_reach_with_score(middle):
                left = middle
            else:
                right = middle - 1

        return left

test_cases = [
    [3, [[0, 1, 5], [1, 3, 10], [0, 2, 3], [2, 3, 4]], [True, True, True, True], 10],
    [
        6,
        [[0, 1, 7], [1, 4, 5], [0, 2, 6], [2, 3, 6], [3, 4, 2], [2, 4, 6]],
        [True, True, True, False, True],
        12,
    ],
    [0, [[0, 1, 0], [1, 2, 0]], [True, True, True], 0],
    [-1, [[0, 1, 5], [1, 2, 5]], [True, True, True], 9],
    [-1, [], [True, True], 0],
]
solution = Solution()
for expected, edges, online, k in test_cases:
    actual = solution.findMaxPathScore(edges, online, k)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: edges: {edges}, online: {online}, k: {k}")

print("Ran all tests")
