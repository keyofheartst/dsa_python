# Library Management System - Django Web App

## 1. Tính năng chính
- Đăng nhập/quản lý người dùng (admin/thủ thư)
- Quản lý sách (thêm, sửa, xóa, tìm kiếm)
- Quản lý người mượn (user/member)
- Quản lý mượn/trả sách
- Tìm kiếm, lọc sách
- Thống kê đơn giản (sách đang cho mượn, sách đã trả...)

## 2. Công nghệ sử dụng
- Backend: Django (Python)
- Database: SQLite (mặc định Django)
- Frontend: Django Template (HTML/CSS cơ bản), Bootstrap tùy chọn

## 3. Cấu trúc dự án
```
library_project/
├── library_app/
│   ├── migrations/
│   ├── templates/
│   │   └── library_app/
│   │        ├── base.html
│   │        ├── index.html
│   │        ├── book_list.html
│   │        ├── book_form.html
│   │        ├── member_list.html
│   │        ├── borrow_list.html
│   │        └── borrow_form.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── library_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3
├── manage.py
└── README.md
```

## 4. Mô hình dữ liệu (models.py)
- Book: id, title, author, category, published_date, status, ...
- Member: id, name, email, join_date, ...
- Borrow: id, book, member, borrow_date, return_date, returned (bool)

## 5. Luồng hoạt động cơ bản
- Admin đăng nhập, thao tác CRUD cho Sách và Member
- Cho mượn sách: chọn sách, chọn member, nhập ngày mượn/trả
- Trả sách: đánh dấu returned
- Tìm kiếm/lọc sách, member

## 6. Chạy thử
```bash
git clone <repo>
cd library_project
python -m venv venv
source venv/bin/activate
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Truy cập: [http://127.0.0.1:8001](http://127.0.0.1:8001)

Redis set up
pip install django-redis