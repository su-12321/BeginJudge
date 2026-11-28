# Register your models here.
from django.contrib import admin
from .models import Submission


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "problem", "language", "status", "score", "submit_time"]
    list_filter = ["status", "language"]
    search_fields = ["user__username", "problem__title"]
