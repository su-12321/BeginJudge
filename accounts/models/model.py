from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.

class User(AbstractUser):
    nickname = models.CharField(max_length=64, blank=True, default="", verbose_name="昵称")
    avatar = models.ImageField(upload_to="avatars/%Y/%m/", blank=True, null=True, verbose_name="头像")
    bio = models.TextField(blank=True, default="", verbose_name="个人简介")

    class Meta:
        db_table = "sys_user"
        verbose_name = "用户"
        verbose_name_plural = verbose_name
        ordering = ["-id"]

    def __str__(self):
        return self.username
