from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # 列表页展示字段
    list_display = ["id", "username", "nickname", "email", "is_staff", "is_active", "date_joined"]
    # 列表页可点击进入详情的字段
    list_display_links = ["id", "username"]
    # 搜索字段
    search_fields = ["username", "nickname", "email"]
    # 右侧筛选器
    list_filter = ["is_staff", "is_active", "date_joined"]
    # 默认排序
    ordering = ["-id"]

    # 编辑用户时的字段分组
    fieldsets = UserAdmin.fieldsets + (
        ("扩展信息", {"fields": ("nickname", "avatar", "bio")}),
    )

    # 新增用户时的字段分组
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("扩展信息", {
            "classes": ("wide",),
            "fields": ("nickname", "avatar", "bio"),
        }),
    )
