class Solution:
    # Keep the two largest and two smallest values while scanning once
    # The best pair is among the two largest, the two smallest, or opposite extremes
    # Replace a number with the maximum allowed magnitude and choose its sign
    # Time O(n)
    # Space O(1)
    def maxProduct(self, nums: list[int]) -> int:
        first = 0
        second = 0

        for num in nums:
            val = abs(num)
            if val > first:
                second = first
                first = val
            elif val > second:
                second = val
        return first * second * (10 ** 5)

    # Sort once and check the same extreme pairs
    # Time O(nlogn)
    # Space O(n)
    def maxProductSort(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)

        pair_candidates = [
            nums[0] * nums[1],
            nums[0] * nums[n - 1],
            nums[n - 2] * nums[n - 1],
        ]

        return 100000 * max(abs(pair) for pair in pair_candidates)

test_cases = [
    [3500000, [-5, 7, 0]],
    [1200000, [-4, -2, -1, -3]],
    [0, [0, 10, 0]],
]
solution = Solution()
for expected, nums in test_cases:
    for method in (solution.maxProduct, solution.maxProductSort):
        actual = method(nums.copy())
        if expected != actual:
            print(f"FAILED TEST! Expected {expected} but got {actual}")
            print(f"\tINPUTS: nums: {nums}")

print("Ran all tests")
