# Create your models here.
from django.db import models
from django.conf import settings
from problems.models import Problem


class Contest(models.Model):
    STATUS_CHOICES = [
        ("upcoming", "未开始"),
        ("running", "进行中"),
        ("ended", "已结束"),
    ]
    title = models.CharField(max_length=128, verbose_name="比赛标题")
    description = models.TextField(blank=True, verbose_name="比赛描述")
    start_time = models.DateTimeField(verbose_name="开始时间")
    end_time = models.DateTimeField(verbose_name="结束时间")
    freeze_time = models.DateTimeField(null=True, blank=True, verbose_name="封榜时间")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    is_public = models.BooleanField(default=True, verbose_name="是否公开")

    class Meta:
        db_table = "contest"
        verbose_name = "比赛"
        verbose_name_plural = verbose_name
        ordering = ["-start_time"]

    def __str__(self):
        return self.title


class ContestProblem(models.Model):
    contest = models.ForeignKey(Contest, on_delete=models.CASCADE, related_name="problems")
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE)
    order = models.IntegerField(default=0, verbose_name="排序")
    score = models.IntegerField(default=100, verbose_name="分值")

    class Meta:
        db_table = "contest_problem"
        verbose_name = "比赛题目"
        verbose_name_plural = verbose_name
        ordering = ["order", "id"]


class ContestParticipant(models.Model):
    contest = models.ForeignKey(Contest, on_delete=models.CASCADE, related_name="participants")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    register_time = models.DateTimeField(auto_now_add=True, verbose_name="报名时间")

    class Meta:
        db_table = "contest_participant"
        verbose_name = "比赛参赛人员"
        verbose_name_plural = verbose_name
        unique_together = ("contest", "user")
