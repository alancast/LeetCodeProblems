from math import isclose


class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.orders_until_discount = n
        self.discount = discount
        self.customer_count = 0
        self.prices = dict(zip(products, prices, strict=True))

    # Sum the products and quantities, then discount every nth customer's bill
    # Time O(k), where k is the number of products in this order
    # Space O(1) per bill
    def getBill(self, product: list[int], amount: list[int]) -> float:
        subtotal = sum(
            self.prices[product_id] * quantity
            for product_id, quantity in zip(product, amount, strict=True)
        )
        self.customer_count += 1

        if self.customer_count % self.orders_until_discount == 0:
            subtotal *= (100 - self.discount) / 100

        return float(subtotal)

test_cases = [
    [500.0, [1, 2], [1, 2]],
    [4000.0, [3, 7], [10, 10]],
    [800.0, [1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]],
    [4000.0, [4], [10]],
    [4000.0, [7, 3], [10, 10]],
    [7350.0, [7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]],
    [2500.0, [2, 3, 5], [5, 3, 2]],
]
cashier = Cashier(3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100])
for expected, product, amount in test_cases:
    actual = cashier.getBill(product, amount)
    if not isclose(expected, actual, abs_tol=1e-5):
        print(f"FAILED TEST! Expected {expected} but got {actual}")
        print(f"\tINPUTS: product: {product}, amount: {amount}")

print("Ran all tests")
