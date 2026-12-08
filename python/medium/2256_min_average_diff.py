class Solution:
    # Keep a running sum for the left side of each index
    # Subtract it from the total to get the right-side sum
    # Compare integer averages and keep the smallest index for ties
    # Time O(n)
    # Space O(1)
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        smallest_difference = 10**9
        answer = 0

        for i, num in enumerate(nums):
            left_sum += num
            left_average = left_sum // (i + 1)
            right_count = n - i - 1
            right_average = (total - left_sum) // right_count if right_count else 0
            difference = abs(left_average - right_average)

            if difference < smallest_difference:
                smallest_difference = difference
                answer = i

        return answer

test_cases = [
    [3, [2, 5, 3, 9, 5, 3]],
    [0, [0]],
]
solution = Solution()
for expected, nums in test_cases:
    actual = solution.minimumAverageDifference(nums)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: nums: {nums}")

print("Ran all tests")
