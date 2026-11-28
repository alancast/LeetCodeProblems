class Solution:
    # Sort items by price to spend budget on the cheapest items first
    # Count factors and how many other item types each one can unlock
    # Free copies are limited to one for each source/target pair
    # Use cheap purchased copies to unlock at most twice the value
    # Time O(nlogn)
    # Space O(n)
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        items.sort(key=lambda item: item[1])
        max_factor = max(factor for factor, _ in items)
        frequency = [0] * (max_factor + 1)

        # Count how many items share each factor
        for factor, _ in items:
            frequency[factor] += 1

        # Add multiples that a factor can unlock for free
        for factor in range(1, max_factor + 1):
            if frequency[factor] > 0:
                for multiple in range(factor * 2, max_factor + 1, factor):
                    frequency[factor] += frequency[multiple]

        cheapest_price = items[0][1]
        answer = 0

        # Buy copies of each sufficiently cheap source item
        for factor, price in items:
            if price > cheapest_price * 2:
                break

            free_copies = frequency[factor] - 1
            purchased_copies = min(free_copies, budget // price)
            answer += purchased_copies * 2
            budget -= purchased_copies * price

        # Spend remaining budget on copies of the cheapest item
        answer += budget // cheapest_price
        return answer

test_cases = [
    [5, [[1, 6], [2, 4], [3, 5]], 19],
    [7, [[2, 8], [1, 10], [6, 6], [4, 12], [5, 20], [5, 17]], 35],
]
solution = Solution()
for expected, items, budget in test_cases:
    actual = solution.maximumSaleItems(items, budget)
    if expected != actual:
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: items: {items}, budget: {budget}")

print("Ran all tests")
