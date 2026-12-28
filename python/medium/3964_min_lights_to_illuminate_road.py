class Solution:
    # Mark positions covered by the existing bulbs
    # Cover each leftmost dark position with a new bulb placed as far right as possible
    # Time O(n)
    # Space O(n)
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        coverage_changes = [0] * (n + 1)

        # Use a difference array to mark the existing bulbs' ranges
        for position, radius in enumerate(lights):
            if radius == 0:
                continue
            left = max(0, position - radius)
            right = min(n - 1, position + radius)
            coverage_changes[left] += 1
            coverage_changes[right + 1] -= 1

        visible = [False] * n
        active_bulbs = 0
        for position in range(n):
            active_bulbs += coverage_changes[position]
            visible[position] = active_bulbs > 0

        additional_bulbs = 0
        for position in range(n):
            if visible[position]:
                continue

            # Place the new bulb one step to the right of this dark position
            bulb_position = min(position + 1, n - 1)
            additional_bulbs += 1
            for covered_position in range(
                max(0, bulb_position - 1), min(n, bulb_position + 2)
            ):
                visible[covered_position] = True

        return additional_bulbs

test_cases = [
    [2, [0, 0, 0, 0]],
    [1, [0, 0, 0, 2, 0]],
    [0, [1]],
    [1, [0]],
    [1, [0, 0]],
    [1, [0, 0, 0]],
]
solution = Solution()
for expected, lights in test_cases:
    actual = solution.minLights(lights)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: lights: {lights}")

print("Ran all tests")
