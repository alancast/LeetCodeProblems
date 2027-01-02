class Solution:
    # Track the two largest distinct digits as they appear.
    # Time O(n)
    # Space O(1)
    def secondHighest(self, s: str) -> int:
        largest = -1
        second_largest = -1

        for char in s:
            if not char.isdigit():
                continue

            digit = int(char)
            if digit > largest:
                second_largest = largest
                largest = digit
            elif largest > digit > second_largest:
                second_largest = digit

        return second_largest

test_cases = [
    [2, "dfa12321afd"],
    [-1, "abc1111"],
    [0, "ck077"],
]
solution = Solution()
for expected, s in test_cases:
    actual = solution.secondHighest(s)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: s: {s}")

print("Ran all tests")
