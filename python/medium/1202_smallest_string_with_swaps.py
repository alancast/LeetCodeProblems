from collections import defaultdict


class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> None:
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1


class Solution:
    # Group indices that can be swapped with one another
    # Sort each group's letters and place the smallest at its earliest index
    # Time O((n + m) * alpha(n) + nlogn)
    # Space O(n)
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        dsu = DSU(len(s))
        for first, second in pairs:
            dsu.union(first, second)

        root_by_index = [dsu.find(index) for index in range(len(s))]
        letters_by_root = defaultdict(list)

        # Collect the letters that can move within each connected group
        for root, char in zip(root_by_index, s, strict=True):
            letters_by_root[root].append(char)

        # Pop the smallest remaining letter for each position in a group
        for letters in letters_by_root.values():
            letters.sort(reverse=True)

        return "".join(letters_by_root[root].pop() for root in root_by_index)

test_cases = [
    ["bacd", "dcab", [[0, 3], [1, 2]]],
    ["abcd", "dcab", [[0, 3], [1, 2], [0, 2]]],
    ["abc", "cba", [[0, 1], [1, 2]]],
]
solution = Solution()
for expected, s, pairs in test_cases:
    actual = solution.smallestStringWithSwaps(s, pairs)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: s: {s}, pairs: {pairs}")

print("Ran all tests")
