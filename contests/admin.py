# Register your models here.
from django.contrib import admin
from .models import Contest, ContestProblem


class ContestProblemInline(admin.TabularInline):
    model = ContestProblem
    extra = 1


@admin.register(Contest)
class ContestAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "start_time", "end_time", "is_public"]
    inlines = [ContestProblemInline]
