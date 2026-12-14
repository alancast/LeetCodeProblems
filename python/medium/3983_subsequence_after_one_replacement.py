class Solution:
    # Track progress with and without using the replacement
    # Each character in t can advance either matching state at most once
    # Time O(m)
    # Space O(1)
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        if n > len(t):
            return False

        matched_without_replacement = 0
        matched_with_replacement = 0

        for char in t:
            if matched_with_replacement < n and char == s[matched_with_replacement]:
                matched_with_replacement += 1
            else:
                # Spend the replacement on the next unmatched character
                matched_with_replacement = max(
                    matched_with_replacement, matched_without_replacement + 1
                )

            if (
                matched_without_replacement < n
                and char == s[matched_without_replacement]
            ):
                matched_without_replacement += 1

            if matched_with_replacement >= n:
                return True

        return False

    # Match the prefix from the left and the suffix from the right
    # A replaced character must fit between those two matched parts
    # Time O(n + m)
    # Space O(n)
    def canMakeSubsequencePrefixSuffix(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        if n > m:
            return False

        # Record where each character in s matches earliest in t
        left_matches = [-1] * n
        t_index = 0
        for i, char in enumerate(s):
            while t_index < m and t[t_index] != char:
                t_index += 1
            if t_index == m:
                break
            left_matches[i] = t_index
            t_index += 1

        if left_matches[-1] != -1:
            return True

        # Record where each character in s matches latest in t
        right_matches = [m] * n
        t_index = m - 1
        for i in range(n - 1, -1, -1):
            while t_index >= 0 and t[t_index] != s[i]:
                t_index -= 1
            if t_index < 0:
                break
            right_matches[i] = t_index
            t_index -= 1

        # Try replacing each character while keeping the other matches ordered
        for i in range(n):
            prefix_end = left_matches[i - 1] if i > 0 else -1
            suffix_start = right_matches[i + 1] if i + 1 < n else m
            prefix_matches = prefix_end != -1 or i == 0
            suffix_matches = suffix_start != m or i == n - 1
            if prefix_matches and suffix_matches and suffix_start > prefix_end + 1:
                return True

        return False

test_cases = [
    [True, "cat", "chat"],
    [False, "plane", "apple"],
    [True, "abc", "abc"],
    [True, "abc", "xbc"],
    [False, "abc", "ab"],
]
solution = Solution()
for expected, s, t in test_cases:
    for method in (
        solution.canMakeSubsequence,
        solution.canMakeSubsequencePrefixSuffix,
    ):
        actual = method(s, t)
        if expected != actual:
            print(f"FAILED TEST! Expected {expected} but got {actual}")
            print(f"\tINPUTS: s: {s}, t: {t}")

print("Ran all tests")
