from functools import lru_cache


class Solution:
    # Track how many wildcard characters from s1 still need matching in s2
    # Parse each run of digits as one, two, or three separate numbers
    # Time O(n * m * d), where d is the possible wildcard-length difference
    # Space O(n * m * d)
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)

        @lru_cache(None)
        def can_match(i: int, j: int, difference: int) -> bool:
            if i == n and j == m:
                return difference == 0

            matched = False

            # A number can be split into multiple encoded lengths
            if i < n and s1[i].isdigit():
                value = 0
                end = i
                while end < n and s1[end].isdigit():
                    value = value * 10 + int(s1[end])
                    if can_match(end + 1, j, difference + value):
                        matched = True
                        break
                    end += 1

            if not matched and j < m and s2[j].isdigit():
                value = 0
                end = j
                while end < m and s2[end].isdigit():
                    value = value * 10 + int(s2[end])
                    if can_match(i, end + 1, difference - value):
                        matched = True
                        break
                    end += 1

            # Consume a literal character against unmatched wildcard length
            if not matched and difference > 0 and j < m and s2[j].isalpha():
                matched = can_match(i, j + 1, difference - 1)
            elif not matched and difference < 0 and i < n and s1[i].isalpha():
                matched = can_match(i + 1, j, difference + 1)

            # With no outstanding wildcard, matching literals must be equal
            if not matched and (
                difference == 0
                and i < n
                and j < m
                and s1[i].isalpha()
                and s2[j].isalpha()
                and s1[i] == s2[j]
            ):
                matched = can_match(i + 1, j + 1, 0)

            return matched

        return can_match(0, 0, 0)

test_cases = [
    [True, "internationalization", "i18n"],
    [True, "l123e", "44"],
    [False, "a5b", "c5b"],
    [True, "a2", "2a"],
    [True, "3", "111"],
    [False, "a", "2"],
]
solution = Solution()
for expected, s1, s2 in test_cases:
    actual = solution.possiblyEquals(s1, s2)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: s1: {s1}, s2: {s2}")

print("Ran all tests")
