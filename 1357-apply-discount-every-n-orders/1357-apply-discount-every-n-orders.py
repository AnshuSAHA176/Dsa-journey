class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.count = 0
        self.discount = discount
        self.products = products
        self.prices = prices
        self.price_map = dict(zip(products, prices))
        self.n = n

    def getBill(self, product: list[int], amount: list[int]) -> float:
        total = 0
        for i in range(len(product)):
            total += self.price_map[product[i]]*amount[i]

        self.count+=1
        print(self.price_map)
        return (
            total * ((100 - self.discount) / 100) if self.count % self.n == 0 else total
        )

