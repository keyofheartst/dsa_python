from price_book_node import PriceNode
from book import Book 
def insert_price_node(root: PriceNode, book: Book) -> PriceNode:
    """Chèn sách vào cây theo khoảng giá."""
    if not root:
        root = PriceNode(book.price)
        root.books.append(book)
        return root
    if book.price < root.price:
        root.left = insert_price_node(root.left, book)
    elif book.price > root.price:
        root.right = insert_price_node(root.right, book)
    else:
        root.books.append(book)
    return root

def build_price_tree(books: list[Book]) -> PriceNode:
    """Xây dựng cây từ danh sách sách."""
    root = None
    for book in books:
        root = insert_price_node(root, book)
    return root
