from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Book
from django.conf import settings

@receiver([post_save, post_delete], sender=Book)
def clear_book_id_cache(sender, **kwargs):
    """
    Xóa cache danh sách ID mỗi khi Book được tạo, sửa hoặc xóa
    """
    cache.delete(settings.ID_LIST_CACHE_KEY)
