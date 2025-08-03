from io import BytesIO
from pathlib import Path

from django.db import models
from django.conf import settings
from django.core.files.base import ContentFile
from PIL import Image


class Todo(models.Model):
    title = models.CharField('제목', max_length=100)
    description = models.TextField('본문')
    start_date = models.DateField('시작일')
    end_date = models.DateField('마감일')
    is_completed = models.BooleanField('완료여부', default=False)

    completed_image = models.ImageField(
        '완료 이미지',
        upload_to='todos/images/',
        null=True, blank=True
    )
    thumbnail = models.ImageField(
        '썸네일',
        upload_to='todos/thumbnails/',
        default='todos/thumbnails/default.png',
        null=True, blank=True
    )

    created_at = models.DateTimeField('생성일', auto_now_add=True)
    modified_at = models.DateTimeField('수정일', auto_now=True)

    class Meta:
        verbose_name = '할 일'
        verbose_name_plural = '할 일 목록'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        # 1) 부모 저장 호출하여 completed_image 경로 확보
        super().save(*args, **kwargs)

        # 2) 완료 이미지가 있으면 썸네일 생성
        if self.completed_image:
            img = Image.open(self.completed_image.path)
            img.thumbnail((150, 150), Image.Resampling.LANCZOS)

            buffer = BytesIO()
            fmt = img.format or 'JPEG'
            img.save(buffer, format=fmt)
            buffer.seek(0)

            name = Path(self.completed_image.name)
            stem = name.stem
            ext = name.suffix.lstrip('.')
            thumb_name = f"{stem}_thumb.{ext}"

            self.thumbnail.save(
                thumb_name,
                ContentFile(buffer.read()),
                save=False
            )
            buffer.close()

            # 3) thumbnail 필드 업데이트
            super().save(*args, **kwargs)


class Comment(models.Model):
    todo = models.ForeignKey(
        Todo,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='할 일'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='작성자'
    )
    message = models.TextField('내용', max_length=200)
    created_at = models.DateTimeField('작성일', auto_now_add=True)
    updated_at = models.DateTimeField('수정일', auto_now=True)

    class Meta:
        verbose_name = '댓글'
        verbose_name_plural = '댓글 목록'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} on "{self.todo.title}" → {self.message[:20]}'