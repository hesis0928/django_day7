from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin
from .models import Todo, Comment


@admin.register(Todo)
class TodoAdmin(SummernoteModelAdmin):
    summernote_fields = ('description',)
    list_display       = ('title', 'user', 'is_completed', 'created_at')
    fieldsets = (
        (None, {
            'fields': (
                'user', 'title', 'description',
                'start_date', 'end_date', 'is_completed',
                'completed_image', 'thumbnail'
            )
        }),
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display    = ('todo', 'user', 'created_at')
    readonly_fields = ('created_at', 'updated_at')
