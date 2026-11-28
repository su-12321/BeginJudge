# Register your models here.
from django.contrib import admin
from .models import Article, Image


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "author", "is_public", "create_time"]
    search_fields = ["title"]


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ["id", "file", "uploader", "upload_time"]
