

class Solution:
    ALPHABET_WRAP_DISTANCE = ord("z") - ord("a")

    # Scan left to right and remove a pair as soon as it becomes adjacent
    # The stack keeps the remaining prefix after all required removals
    # Time O(n)
    # Space O(n)
    def resultingString(self, s: str) -> str:
        remaining = []

        for char in s:
            if remaining:
                difference = abs(ord(remaining[-1]) - ord(char))
                if difference in {1, self.ALPHABET_WRAP_DISTANCE}:
                    remaining.pop()
                    continue

            remaining.append(char)

        return "".join(remaining)

test_cases = [
    ["c", "abc"],
    ["", "adcb"],
    ["db", "zadb"],
]
solution = Solution()
for expected, s in test_cases:
    actual = solution.resultingString(s)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: s: {s}")

print("Ran all tests")
