class Solution:
    # Place a bucket to the right when possible, since it can feed the next hamster
    # Skip the bucket position and the hamster it feeds
    # Time O(n)
    # Space O(1)
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i = 0
        answer = 0

        while i < n:
            if hamsters[i] == "H":
                if i + 1 < n and hamsters[i + 1] == ".":
                    answer += 1
                    i += 2
                elif i > 0 and hamsters[i - 1] == ".":
                    answer += 1
                else:
                    return -1

            i += 1

        return answer

    # Mark placed buckets in a copy of the input while scanning
    # Time O(n)
    # Space O(n)
    def minimumBucketsWithLayout(self, hamsters: str) -> int:
        layout = list(hamsters)
        answer = 0

        for i, spot in enumerate(layout):
            if spot != "H":
                continue

            # A bucket placed for the previous hamster already feeds this one
            if i > 0 and layout[i - 1] == "B":
                continue

            if i + 1 < len(layout) and layout[i + 1] == ".":
                layout[i + 1] = "B"
                answer += 1
            elif i > 0 and layout[i - 1] == ".":
                layout[i - 1] = "B"
                answer += 1
            else:
                return -1

        return answer

test_cases = [
    [2, "H..H"],
    [1, ".H.H."],
    [-1, ".HHH."],
    [-1, "H"],
    [1, "H."],
    [1, "H.H"],
]
solution = Solution()
for expected, hamsters in test_cases:
    for method in (solution.minimumBuckets, solution.minimumBucketsWithLayout):
        actual = method(hamsters)
        if expected != actual:
            print(f"FAILED TEST! Expected {expected} but got {actual}")
            print(f"\tINPUTS: hamsters: {hamsters}")

print("Ran all tests")
