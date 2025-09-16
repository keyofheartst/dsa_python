from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('books/', views.book_list, name='book_list'),
    path('books/add/', views.book_create, name='book_create'),
    path('books/<int:pk>/edit/', views.book_edit, name='book_edit'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),
    path('borrows/', views.borrow_list, name='borrow_list'),
    path('borrows/add/', views.borrow_create, name='borrow_create'),
    path('borrows/<int:pk>/return/', views.borrow_return, name='borrow_return'),
]