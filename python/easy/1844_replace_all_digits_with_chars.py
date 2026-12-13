class Solution:
    # Shift each digit forward from the letter immediately before it
    # Build a character list so each position can be updated once
    # Time O(n)
    # Space O(n)
    def replaceDigits(self, s: str) -> str:
        answer = list(s)

        for i in range(1, len(s), 2):
            answer[i] = chr(ord(s[i - 1]) + int(s[i]))

        return "".join(answer)

test_cases = [
    ["abcdef", "a1c1e1"],
    ["abbdcfdhe", "a1b2c3d4e"],
]
solution = Solution()
for expected, s in test_cases:
    actual = solution.replaceDigits(s)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: s: {s}")

print("Ran all tests")
