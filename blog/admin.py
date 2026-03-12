from django.contrib import admin
from .models import Post, Comment
# Register your models here.

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    fields = ["title", "text", "image", "author"]

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'post', 'short_text', 'created_date', 'ip_address', 'is_approved')
    list_filter = ('is_approved', 'created_date')
    search_fields = ('author_name', 'text', 'ip_address')
    actions = ['approve_comments', 'reject_comments']

    def short_text(self, obj):
        return obj.text[:50] + "..." if len(obj.text) > 50 else obj.text

    short_text.short_description = "Текст"

    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)

    approve_comments.short_description = "Одобрить выбранные комментарии"

    def reject_comments(self, request, queryset):
        queryset.update(is_approved=False)

    reject_comments.short_description = "Отклонить выбранные комментарии"

