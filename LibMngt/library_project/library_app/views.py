from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Book, Borrow, Member
from .forms import BookForm, BorrowForm
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from library_project import settings
from django.core.cache import cache
from django_redis import get_redis_connection
from redis.exceptions import RedisError, ConnectionError as RedisConnectionError
def home(request):
    page = int(request.GET.get('page', 1))
    cursor = request.GET.get('cursor')
    use_fallback = False

    # 1. OFFSET-CACHED CHO PAGES ĐẦU
    if page <= settings.PAGE_THRESHOLD:
        all_ids = None

        # Thử lấy list ID từ Redis
        try:
            all_ids = cache.get(settings.ID_LIST_CACHE_KEY)
        except (ConnectionInterrupted, RedisError):
            use_fallback = True

        # Nếu Redis trả về None, build và set lại
        if not use_fallback and all_ids is None:
            try:
                all_ids = list(
                    Book.objects
                        .order_by('-created_at')
                        .values_list('id', flat=True)
                )
                cache.set(settings.ID_LIST_CACHE_KEY, all_ids, settings.ID_LIST_TTL)
            except (ConnectionInterrupted, RedisError):
                use_fallback = True

        # Nếu Redis lỗi, fallback về Django Paginator
        if use_fallback:
            books_list = Book.objects.order_by('-created_at')
            paginator = Paginator(books_list, settings.PAGE_SIZE)
            page_obj = paginator.get_page(page)
            return render(request, 'library_app/home.html', {
                'page_obj': page_obj,
            })

        # Offset-slice trên list ID cached
        start = (page - 1) * settings.PAGE_SIZE
        end = start + settings.PAGE_SIZE
        ids_slice = all_ids[start:end]
        books_page = Book.objects.filter(id__in=ids_slice)\
                                 .order_by('-created_at')

        # Tạo page_obj giống Paginator API
        paginator = Paginator(all_ids, settings.PAGE_SIZE)
        page_obj = paginator.get_page(page)
        page_obj.object_list = books_page

        return render(request, 'library_app/home.html', {
            'page_obj': page_obj,
        })

    # 2. KEYSET PAGINATION CHO PAGES SÂU
    try:
        books_qs, next_cursor = get_page_keyset(cursor, settings.PAGE_SIZE)
    except Exception:
        # Fallback nếu helper ném lỗi
        books_list = Book.objects.order_by('-created_at')
        paginator = Paginator(books_list, settings.PAGE_SIZE)
        page_obj = paginator.get_page(page)
        return render(request, 'library_app/home.html', {
            'page_obj': page_obj,
        })

    return render(request, 'library_app/home_keyset.html', {
        'books': books_qs,
        'next_cursor': next_cursor,
    })
@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'library_app/book_list.html', {'books': books})

@login_required
@user_passes_test(lambda u: u.is_staff)
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'library_app/book_form.html', {'form': form})

@login_required
@user_passes_test(lambda u: u.is_staff)
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'library_app/book_form.html', {'form': form, 'edit': True})

@login_required
@user_passes_test(lambda u: u.is_staff)
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect('book_list')

@login_required
def borrow_list(request):
    if request.user.is_staff:
        borrows = Borrow.objects.all()
    else:
        member = get_object_or_404(Member, user=request.user)
        borrows = Borrow.objects.filter(member=member)
    return render(request, 'library_app/borrow_list.html', {'borrows': borrows})

@login_required
def borrow_create(request):
    if request.method == 'POST':
        form = BorrowForm(request.POST)
        if form.is_valid():
            borrow = form.save(commit=False)
            borrow.returned = False
            borrow.save()
            book = borrow.book
            book.available = False
            book.save()
            return redirect('borrow_list')
    else:
        form = BorrowForm()
    return render(request, 'library_app/borrow_form.html', {'form': form})

@login_required
def borrow_return(request, pk):
    borrow = get_object_or_404(Borrow, pk=pk)
    borrow.returned = True
    borrow.book.available = True
    borrow.book.save()
    borrow.save()
    return redirect('borrow_list')
