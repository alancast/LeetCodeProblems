class Solution:
    # The four operations only create three independent bulb states
    # Enumerate parity combinations and represent each state with first m bulbs
    # Time O(16 * min(n, 3)) = O(1)
    # Space O(16 * min(n, 3)) = O(1)
    def flipLights(self, n: int, presses: int) -> int:
        states = set()
        number_of_bulbs = min(n, 3)

        for button_mask in range(16):
            minimum_presses = button_mask.bit_count()
            if minimum_presses > presses:
                continue
            if (presses - minimum_presses) % 2 != 0:
                continue

            state = []
            for index in range(number_of_bulbs):
                value = 1
                if button_mask & 1:
                    value ^= 1
                if button_mask & 2 and index % 2 == 1:
                    value ^= 1
                if button_mask & 4 and index % 2 == 0:
                    value ^= 1
                if button_mask & 8 and index % 3 == 0:
                    value ^= 1
                state.append(value)
            states.add(tuple(state))

        return len(states)

    # Four button patterns are XOR operations
    # Enumerate the 16 parity combinations of those patterns
    # Time O(16 * n)
    # Space O(n)
    def flipLightsEnumerateBulbs(self, n: int, presses: int) -> int:
        states = set()

        for button_mask in range(16):
            minimum_presses = button_mask.bit_count()

            if minimum_presses > presses:
                continue
            if (presses - minimum_presses) % 2 != 0:
                continue

            bulbs = []
            for index in range(n):
                should_flip = (
                    bool(button_mask & 1)
                    ^ (bool(button_mask & 2) and index % 2 == 1)
                    ^ (bool(button_mask & 4) and index % 2 == 0)
                    ^ (bool(button_mask & 8) and index % 3 == 0)
                )
                bulbs.append(not should_flip)

            states.add(tuple(bulbs))

        return len(states)

test_cases = [
    [2, 1, 1],
    [3, 2, 1],
    [4, 3, 1],
    [1, 1, 0],
    [7, 3, 2],
]
solution = Solution()
for expected, n, presses in test_cases:
    for method in (
        solution.flipLights,
        solution.flipLightsEnumerateBulbs,
    ):
        actual = method(n, presses)
        if expected != actual:
            print(f"FAILED TEST! Expected {expected} but got {actual}")
            print(f"\tINPUTS: n: {n}, presses: {presses}")

print("Ran all tests")
