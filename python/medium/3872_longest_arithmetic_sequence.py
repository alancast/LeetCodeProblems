class Solution:
    # Scan arithmetic runs and adjust the current difference after a replacement
    # Time O(n)
    # Space O(1)
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        answer = 3
        left = 0
        previous = nums[1]
        difference = previous - nums[0]
        right = 2

        while right < n:
            current = nums[right]
            next_difference = current - previous
            if next_difference == difference:
                previous = current
                right += 1
                continue

            double_difference = difference * 2
            if right + 1 < n and nums[right + 1] - previous == double_difference:
                scan = right + 2
                scan_previous = nums[right + 1]
                while scan < n and nums[scan] - scan_previous == difference:
                    scan_previous = nums[scan]
                    scan += 1

                answer = max(answer, scan - left)
                if scan > right + 2:
                    left = right + 1
                    right = scan
                    previous = scan_previous
                    if n - left + 2 <= answer:
                        return answer
                    continue
            elif left > 1 and nums[left] - nums[left - 2] == double_difference:
                answer = max(answer, right - left + 2)
            else:
                answer = max(answer, right - left + 1)

            difference = next_difference
            left = right - 1
            previous = current
            if n - left + 2 <= answer:
                return answer
            right += 1

        if left > 1 and nums[left] - nums[left - 2] == difference * 2:
            answer = max(answer, n - left + 2)
        else:
            tail_length = n - left + (1 if left > 0 else 0)
            answer = max(answer, tail_length)

        return answer

    def _getRunLengths(self, nums: list[int]) -> tuple[list[int], list[int]]:
        n = len(nums)
        increasing_from_left = [1] * n
        increasing_from_right = [1] * n

        # Find the longest arithmetic run ending at each index
        for i in range(1, n):
            if i == 1 or nums[i] - nums[i - 1] != nums[i - 1] - nums[i - 2]:
                increasing_from_left[i] = 2
            else:
                increasing_from_left[i] = increasing_from_left[i - 1] + 1

        # Find the longest arithmetic run starting at each index
        for i in range(n - 2, -1, -1):
            if i == n - 2 or nums[i + 1] - nums[i] != nums[i + 2] - nums[i + 1]:
                increasing_from_right[i] = 2
            else:
                increasing_from_right[i] = increasing_from_right[i + 1] + 1

        return increasing_from_left, increasing_from_right

    # Track arithmetic runs ending and starting at every index
    # Replace one value to extend a run or bridge runs with a matching difference
    # Time O(n)
    # Space O(n)
    def longestArithmeticRuns(self, nums: list[int]) -> int:
        n = len(nums)
        increasing_from_left, increasing_from_right = self._getRunLengths(nums)

        answer = max(increasing_from_left)

        # Replacing an endpoint can extend the adjacent arithmetic run
        for i in range(n):
            if i > 0:
                answer = max(answer, increasing_from_left[i - 1] + 1)
            if i + 1 < n:
                answer = max(answer, increasing_from_right[i + 1] + 1)

        # Replace an interior value with the midpoint of its two neighbors
        for i in range(1, n - 1):
            difference = nums[i + 1] - nums[i - 1]
            if difference % 2 != 0:
                continue

            step = difference // 2
            left_length = 1
            right_length = 1

            if i > 1 and nums[i - 1] - nums[i - 2] == step:
                left_length = increasing_from_left[i - 1]
            if i + 2 < n and nums[i + 2] - nums[i + 1] == step:
                right_length = increasing_from_right[i + 1]

            answer = max(answer, left_length + 1 + right_length)

        return min(answer, n)

test_cases = [
    [5, [9, 7, 5, 10, 1]],
    [3, [1, 2, 6, 7]],
    [4, [1, 3, 5, 10, 12]],
    [5, [1, 2, 4, 6, 8]],
]
solution = Solution()
for expected, nums in test_cases:
    for method in (solution.longestArithmetic, solution.longestArithmeticRuns):
        actual = method(nums)
        if expected != actual:
            print(f"FAILED TEST! Expected {expected} but got {actual}")
            print(f"\tINPUTS: nums: {nums}")

print("Ran all tests")
