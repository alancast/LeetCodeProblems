class Solution:
    # Map each number to its index instead of searching or rescanning nums
    # Update both the array and map after every replacement
    # Time O(n + m)
    # Space O(n)
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        index_by_value = {value: i for i, value in enumerate(nums)}

        for old_value, new_value in operations:
            index = index_by_value.pop(old_value)
            nums[index] = new_value
            index_by_value[new_value] = index

        return nums

test_cases = [
    [[3, 2, 7, 1], [1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]],
    [[2, 1], [1, 2], [[1, 3], [2, 1], [3, 2]]],
]
solution = Solution()
for expected, nums, operations in test_cases:
    actual = solution.arrayChange(nums, operations)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: nums: {nums}, operations: {operations}")

print("Ran all tests")
