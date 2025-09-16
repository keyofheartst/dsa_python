import csv
from book import Book
from typing import List
import time
from collections import defaultdict
from price_book_node import PriceNode
#import matplotlib.pyplot as plt
def read_book_info(file_name: str) -> list[Book]:
    books = []
    try:
        with open(file_name,mode='r',encoding='utf-8') as file:
            it_reader = csv.DictReader(file)
            for row in it_reader:
                try:
                    book = Book(
                        id = int(row['id']),
                            title = row['title'].strip(),
                            author = row['author'].strip(),
                            price = float(row['price']),
                            category = row['category'].strip()
                        )
                    books.append(book)
                except(ValueError, KeyError) as e:
                    print(f"Error parsing row {row}: {e}")
    except FileNotFoundError as e:
        print(f"Lỗi: Không tìm thấy file - {e}")
    except IOError as e:
        print(f"Lỗi đầu vào/đầu ra: {e}")
    finally:
        if 'file' in locals() and not file.closed:
            file.close()
        print("Đã đóng file.")
    return books

def linear_search(books:list[Book],keyword: str) -> list[Book]:
    keyword = keyword.lower()
    results = []
    for book in books:
        if keyword in book.title.lower() or keyword in book.author.lower():
            results.append(book)
    return results
def binary_search(books: List[Book], keyword: str) -> List[Book]:
    results = []
    # Sắp xếp sách theo title (từ điển, không phân biệt hoa thường)
    order_books = sorted(books, key=lambda book: book.title.lower())

    left = 0
    right = len(order_books) - 1

    while left <= right:
        mid = (left + right) // 2
        mid_title = order_books[mid].title.lower()
        key = keyword.lower()

        if mid_title == key:
            # Tìm thấy 1 kết quả, nhưng có thể có nhiều sách trùng tên
            # Tìm các sách trùng tên ở xung quanh mid
            results.append(order_books[mid])

            # Tìm bên trái mid
            i = mid - 1
            while i >= 0 and order_books[i].title.lower() == key:
                results.append(order_books[i])
                i -= 1

            # Tìm bên phải mid
            i = mid + 1
            while i < len(order_books) and order_books[i].title.lower() == key:
                results.append(order_books[i])
                i += 1

            return results  # Trả về danh sách sách trùng tên

        elif mid_title < key:
            left = mid + 1
        else:
            right = mid - 1

    # Nếu không tìm thấy
    return results
    
def partitionList(books: List[Book], low: int, high: int) -> int:
        # partition
    #chọn i = low-1 để khi tăng i lên sẽ sắp xếp từ đầu mảng
    i = low -1
    pivot = books[high]
    for j in range(low, high):
        if(books[j].title <= pivot.title):
            i = i +1
            (books[i], books[j]) = (books[j], books[i])
    (books[i+1], books[high]) = (books[high], books[i+1])
    
    return i+1
def quick_sort_book(books: List[Book], low: int, high: int) -> List:
    # phải tạo bản sao mới không gán result = books
    # bản chất quick sort khi sắp xếp khong tạo ra bản sao
    # mới của đối tượng, mà thay đổi trực tiếp, nên khi khai
    # báo 1 biến mới tham chiếu đến đối tượng gốc cơ bản
    # là đang duplicate 2 đối tượng trỏ đến cùng 1 danh sách
    # bị thay đổi, muốn tạo ra đối tượng rỗng đế chứa kết quả
    # mà không ảnh hưởng list gốc thì tạo ra bản sao, k phải tham chiếu
    results = books.copy()
    
    if low < high:
        pi = partitionList(books, low, high)
        results = quick_sort_book(books, low, pi - 1)
        results = quick_sort_book(books, pi + 1, high)
    return results

def mergesort(books: list[Book], key=lambda x: x.title) -> list[Book]:
    """Sắp xếp theo title (mặc định) bằng MergeSort."""
    if len(books) <= 1:
        return books
    mid = len(books) // 2
    left = mergesort(books[:mid], key)
    right = mergesort(books[mid:], key)
    return merge(left, right, key)

def merge(left: list[Book], right: list[Book], key) -> list[Book]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def stats_by_category(books: list[Book]) -> dict[str, int]:
    """Thống kê số sách mỗi category dùng Hash Table."""
#     stats = defaultdict(int)
#     for book in books:
#         stats[book.category] =  stats[book.category] + 1 # dict[key] = value
    stats = {}
    for book in books:
        if book.category in stats:
            stats[book.category] += 1
        else:
            stats[book.category] = 1
        
    return stats
def show_stats(stats: dict[str, int]):
    """Visualize bằng matplotlib."""
#     categories = list(stats.keys())
#     counts = list(stats.values())
#     
#     plt.bar(categories, counts)
#     plt.xlabel('Category')
#     plt.ylabel('Number of Books')
#     plt.title('Books per Category')
#     plt.xticks(rotation=45)
#     plt.show()
    print("abc")
    #return root
    return None
def measure_time(func, *args):
    start_time = time.perf_counter()    # Bắt đầu đo thời gian
    result = func(*args)                # Thực thi hàm với các đối số truyền vào
    end_time = time.perf_counter()      # Kết thúc đo thời gian
    elapsed_time = end_time - start_time
    return elapsed_time, result

def pre_order(node: PriceNode):
    if node:
        # In giá của node
        print(f"Price: {node.price}")
        # In từng cuốn sách trong node
        for book in node.books:
            print(f"  - {book.title} (Price: {book.price})")
        # Duyệt cây con trái
        pre_order(node.left)
        # Duyệt cây con phải
        pre_order(node.right)