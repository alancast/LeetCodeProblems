class Solution:
    # Scan non-decreasing runs and check whether one replacement can join neighbors
    # Time O(n)
    # Space O(1)
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        answer = 1
        previous_length = 0
        left = 0

        while left < n:
            right = left
            while right + 1 < n and nums[right] <= nums[right + 1]:
                right += 1

            run_length = right - left + 1
            answer = max(answer, min(n, run_length + 1))

            # A replacement at the boundary can sometimes bridge both runs
            if left > 0 and (
                previous_length == 1
                or run_length == 1
                or nums[left - 2] <= nums[left]
                or nums[left - 1] <= nums[left + 1]
            ):
                answer = max(answer, previous_length + run_length)

            previous_length = run_length
            left = right + 1

        return answer

    # Track non-decreasing runs ending and starting at every index
    # Try replacing each index and join the runs on either side when possible
    # Time O(n)
    # Space O(n)
    def longestSubarrayPrefixSuffix(self, nums: list[int]) -> int:
        n = len(nums)
        increasing_from_left = [1] * n
        increasing_from_right = [1] * n

        # Find the longest non-decreasing run ending at each index
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                increasing_from_left[i] = increasing_from_left[i - 1] + 1

        # Find the longest non-decreasing run starting at each index
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                increasing_from_right[i] = increasing_from_right[i + 1] + 1

        answer = max(increasing_from_left)

        # Replace nums[i] to extend the run on either side or bridge both
        for i in range(n):
            left_length = increasing_from_left[i - 1] if i > 0 else 0
            right_length = increasing_from_right[i + 1] if i + 1 < n else 0
            answer = max(answer, left_length + 1, right_length + 1)

            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                answer = max(answer, left_length + right_length + 1)

        return answer

test_cases = [
    [4, [1, 2, 3, 1, 2]],
    [5, [2, 2, 2, 2, 2]],
]
solution = Solution()
for expected, nums in test_cases:
    for method in (solution.longestSubarray, solution.longestSubarrayPrefixSuffix):
        actual = method(nums)
        if expected != actual:
            print(f"FAILED TEST! Expected {expected} but got {actual}")
            print(f"\tINPUTS: nums: {nums}")

print("Ran all tests")
