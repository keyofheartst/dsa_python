import os
import sys
import django
import random
from datetime import timedelta, date

sys.path.append(os.path.abspath(os.path.dirname(__file__) + "/.."))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')
django.setup()

from library_app.models import Book, Member, Borrow
from django.contrib.auth.models import User

# Tạo 100 Users và Members
for i in range(100):
    username = f"user{i+1}"
    email = f"user{i+1}@example.com"
    if not User.objects.filter(username=username).exists():
        user = User.objects.create_user(username=username, email=email, password="123456")
    else:
        user = User.objects.get(username=username)
    if not Member.objects.filter(user=user).exists():
        Member.objects.create(user=user)

# Tạo 100 Books
for i in range(100):
    Book.objects.get_or_create(
        title=f"Sample Book {i+1}",
        author=f"Author {random.randint(1, 50)}",
        category=f"Category {random.randint(1, 10)}",
        published_date=date(2000+random.randint(0, 24), random.randint(1,12), random.randint(1,28)),
        available=True
    )

members = list(Member.objects.all())
books = list(Book.objects.all())

# Tạo 100 Borrow
for i in range(100):
    book = random.choice(books)
    member = random.choice(members)
    borrow_date = date.today() - timedelta(days=random.randint(0, 1000))
    return_date = borrow_date + timedelta(days=random.randint(1, 30))
    returned = random.choice([True, False])

    if not Borrow.objects.filter(book=book, member=member, borrow_date=borrow_date).exists():
        Borrow.objects.create(
            book=book,
            member=member,
            borrow_date=borrow_date,
            return_date=return_date if returned else None,
            returned=returned
        )

print("Data populated!")