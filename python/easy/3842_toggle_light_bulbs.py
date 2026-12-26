class Solution:
    # Count toggles only by parity
    # Odd toggle counts leave the bulb on
    # Time O(n + 100)
    # Space O(100)
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        toggle_counts = [0] * 101

        for bulb in bulbs:
            toggle_counts[bulb] += 1

        return [
            bulb
            for bulb in range(1, 101)
            if toggle_counts[bulb] % 2 == 1
        ]

test_cases = [
    [[20, 30], [10, 30, 20, 10]],
    [[], [100, 100]],
]
solution = Solution()
for expected, bulbs in test_cases:
    actual = solution.toggleLightBulbs(bulbs)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: bulbs: {bulbs}")

print("Ran all tests")
