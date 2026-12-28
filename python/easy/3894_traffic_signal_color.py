class Solution:
    # Stupid easy... just an if else
    # Time O(1)
    # Space O(1)
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:  # noqa: PLR2004
            return "Orange"
        if 30 < timer <= 90:  # noqa: PLR2004
            return "Red"
        return "Invalid"

test_cases = [
    ["Red", 60],
    ["Invalid", 5],
    ["Green", 0],
    ["Orange", 30],
    ["Red", 31],
    ["Red", 90],
    ["Invalid", 91],
]
solution = Solution()
for expected, timer in test_cases:
    actual = solution.trafficSignal(timer)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: timer: {timer}")

print("Ran all tests")
