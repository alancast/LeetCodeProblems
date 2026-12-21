class Solution:
    # Add each value's contribution as a subarray maximum and subtract as minimum
    # Monotonic stacks find the nearest larger and smaller values
    # Time O(n)
    # Space O(n)
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_of_extremes(is_maximum: bool) -> int:
            stack = []
            total = 0

            # Pop values when this index is their next greater or smaller boundary
            for i in range(n + 1):
                while stack and (
                    i == n
                    or (
                        nums[stack[-1]] <= nums[i]
                        if is_maximum
                        else nums[stack[-1]] >= nums[i]
                    )
                ):
                    index = stack.pop()
                    previous = stack[-1] if stack else -1
                    total += nums[index] * (index - previous) * (i - index)

                if i < n:
                    stack.append(i)

            return total

        return sum_of_extremes(True) - sum_of_extremes(False)

test_cases = [
    [4, [1, 2, 3]],
    [4, [1, 3, 3]],
    [59, [4, -2, -3, 4, 1]],
]
solution = Solution()
for expected, nums in test_cases:
    actual = solution.subArrayRanges(nums)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: nums: {nums}")

print("Ran all tests")
