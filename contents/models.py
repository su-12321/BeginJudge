# Create your models here.
from django.db import models
from django.conf import settings


class Article(models.Model):
    title = models.CharField(max_length=128, verbose_name="文章标题")
    content = models.TextField(verbose_name="文章内容")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")
    is_public = models.BooleanField(default=True, verbose_name="是否公开")

    class Meta:
        db_table = "article"
        verbose_name = "文章/笔记"
        verbose_name_plural = verbose_name
        ordering = ["-create_time"]

    def __str__(self):
        return self.title


class Image(models.Model):
    file = models.ImageField(upload_to="images/%Y/%m/", verbose_name="图片文件")
    uploader = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    upload_time = models.DateTimeField(auto_now_add=True, verbose_name="上传时间")
    description = models.CharField(max_length=256, blank=True, default="", verbose_name="描述")

    class Meta:
        db_table = "image"
        verbose_name = "图片资源"
        verbose_name_plural = verbose_name
        ordering = ["-upload_time"]
