class Solution:
    # Treat buying one copy of an item as a one-time choice with a free-copy bonus
    # Use knapsack to choose which item types to buy, then spend leftovers cheaply
    # Time O(n^2 + n * budget)
    # Space O(budget)
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        n = len(items)
        free_copies = [0] * n

        # Count the free copies unlocked by buying each item
        for i, (factor, _) in enumerate(items):
            for j, (other_factor, _) in enumerate(items):
                if i != j and other_factor % factor == 0:
                    free_copies[i] += 1

        # Choose which item types to buy at least once
        dp = [-1] * (budget + 1)
        dp[0] = 0
        for i, (_, price) in enumerate(items):
            for spent in range(budget, price - 1, -1):
                if dp[spent - price] >= 0:
                    dp[spent] = max(
                        dp[spent],
                        dp[spent - price] + free_copies[i] + 1,
                    )

        cheapest_price = min(price for _, price in items)
        answer = 0

        # Use remaining budget to buy as many copies as possible
        for spent, activated_items in enumerate(dp):
            if activated_items >= 0:
                extra_copies = (budget - spent) // cheapest_price
                answer = max(answer, activated_items + extra_copies)

        return answer

test_cases = [
    [4, [[6, 2], [2, 6], [3, 4]], 9],
    [10, [[2, 4], [3, 2], [4, 1], [6, 4], [12, 4]], 8],
]
solution = Solution()
for expected, items, budget in test_cases:
    actual = solution.maximumSaleItems(items, budget)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: items: {items}, budget: {budget}")

print("Ran all tests")
