from .models import Book

def get_page_keyset(cursor=None, size=10):
    """
    Trả về 2 giá trị:
    - QuerySet gồm size bản ghi mới nhất sau cursor (cursor là published_date ISO string)
    - next_cursor: giá trị published_date của bản ghi cuối để làm cursor cho page kế
    """
    qs = Book.objects.order_by('-published_date')
    if cursor:
        qs = qs.filter(published_date__lt=cursor)
    page_objs = qs[:size]
    next_cursor = (
        page_objs.last().published_date.isoformat()
        if page_objs else None
    )
    return page_objs, next_cursor
