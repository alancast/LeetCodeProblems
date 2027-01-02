class Solution:
    # Binary search for the first version that is bad.
    # Time O(logn)
    # Space O(1)
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n

        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1

        return left


# Local stand-in for the LeetCode API, used by the inline tests.
first_bad_version = 0


def isBadVersion(version: int) -> bool:
    return version >= first_bad_version


test_cases = [
    [4, 5, 4],
    [1, 1, 1],
    [10, 10, 10],
]
solution = Solution()
for expected, n, bad_version in test_cases:
    first_bad_version = bad_version
    actual = solution.firstBadVersion(n)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: n: {n}, bad_version: {bad_version}")

print("Ran all tests")
