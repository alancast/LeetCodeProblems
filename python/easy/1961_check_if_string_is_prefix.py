class Solution:
    # Match each word against the next part of s
    # Time O(len(s) + total characters checked)
    # Space O(1)
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        position = 0

        for word in words:
            if not s.startswith(word, position):
                return False

            position += len(word)
            if position == len(s):
                return True
            if position > len(s):
                return False

        return False

test_cases = [
    [True, "iloveleetcode", ["i", "love", "leetcode", "apples"]],
    [False, "iloveleetcode", ["apples", "i", "love", "leetcode"]],
]
solution = Solution()
for expected, s, words in test_cases:
    actual = solution.isPrefixString(s, words)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: s: {s}, words: {words}")

print("Ran all tests")
