from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Book, Borrow, Member
from .forms import BookForm, BorrowForm
from django.contrib.auth.models import User

def home(request):
    books = Book.objects.all()
    return render(request, 'library_app/home.html', {'books': books})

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
