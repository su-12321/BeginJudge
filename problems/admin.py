# Register your models here.
from django.contrib import admin
from .models import Problem, TestCase, ProblemSet  # , ProblemSetItem


class TestCaseInline(admin.TabularInline):
    model = TestCase
    extra = 1


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "difficulty", "time_limit", "memory_limit", "is_public", "create_time"]
    list_filter = ["difficulty", "is_public"]
    search_fields = ["title"]
    inlines = [TestCaseInline]


@admin.register(ProblemSet)
class ProblemSetAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "is_public", "create_time"]
