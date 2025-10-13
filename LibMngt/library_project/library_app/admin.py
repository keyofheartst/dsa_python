from django.contrib import admin

# Register your models here. 
from .models import Book, Member, Borrow
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'description','author', 'category', 'price','stock','created_at')

class BorrowAdmin(admin.ModelAdmin):
    list_display = ('book','member','borrow_date', 'return_date','returned')
    
class MemberAdmin(admin.ModelAdmin):
    list_display = ('user', 'join_date')
    
admin.site.register(Book,BookAdmin)
admin.site.register(Member, MemberAdmin)
admin.site.register(Borrow,BorrowAdmin)