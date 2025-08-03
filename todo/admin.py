from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin
from .models import Todo, Comment

@admin.register(Todo)
class TodoAdmin(SummernoteModelAdmin):
    summernote_fields = ('description',)
    fieldsets = (
        (None, {'fields': ('title', 'description')}),
        ('일정', {'fields': ('start_date', 'end_date', 'is_completed')}),
        ('이미지', {'fields': ('completed_image', 'thumbnail')}),
    )

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('todo', 'user', 'created_at')