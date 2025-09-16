#Main class
from book_service import *
from insert_price_node import *
def main():
    books = read_book_info('input.csv')
    linear_result = linear_search(books,'dune')
    print(len(linear_result))
    binary_result = binary_search(books,'dune')
    print(len(binary_result))
    
    time_linear, linear_result = measure_time(linear_search, books, 'dune')
    time_binary, binary_result = measure_time(binary_search, books, 'dune')

    print(f"Linear search took {time_linear:.6f} seconds")
    print(f"Binary search took {time_binary:.6f} seconds")
    ord_book_asc = quick_sort_book(books,0,len(books)-1)
    for book in ord_book_asc:
        print(book.title)
    sorted_books = mergesort(books, key=lambda x: x.author)
    print("\nBooks sorted by author:")
    for book in sorted_books[:3]:
        print(f"- {book.author}: {book.title}")
        
    stats = stats_by_category(books)
    print("\nStats by category:", stats)
    show_stats(stats)
    
    # 5. Cây giá
    price_tree = build_price_tree(books)
    
    price_tree = build_price_tree(books)

    if price_tree:
        pre_order(price_tree)
    

if __name__ == "__main__":
    main()