class PriceNode:
    """Node cho cây nhị phân phân loại giá sách."""
    def __init__(self, price: float):
        self.price = price
        self.left = None
        self.right = None
        self.books = []
