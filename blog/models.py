from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone



# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    text = models.TextField(verbose_name="Текст")
    image = models.ImageField(upload_to='Post-image',height_field=None, width_field=None, max_length=100)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор')
    published_date = models.DateTimeField(default=timezone.now, verbose_name= 'Опубликовано')


    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author_name = models.CharField(max_length=100, verbose_name="Имя")
    text = models.TextField(verbose_name="Комментарий")
    created_date = models.DateTimeField(auto_now_add=True)

    # Для модерации
    is_approved = models.BooleanField(default=False, verbose_name="Одобрен")

    # Для идентификации (на случай бана)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    session_key = models.CharField(max_length=40, blank=True, db_index=True)

    class Meta:
        ordering = ['-created_date']
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"

    def __str__(self):
        return f"{self.author_name}: {self.text[:30]}..."