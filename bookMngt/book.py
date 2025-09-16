class Book:
    id: int
    title: str
    author: str
    price: float
    category: str
    def __init__(self, id = 1,title="", author="", price=0.0,category =""):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.category = category