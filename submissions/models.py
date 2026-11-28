# Create your models here.
from django.db import models
from django.conf import settings
from problems.models import Problem


class Submission(models.Model):
    STATUS_CHOICES = [
        ("pending", "等待评测"),
        ("judging", "评测中"),
        ("accepted", "通过"),
        ("wrong_answer", "答案错误"),
        ("time_limit", "超时"),
        ("memory_limit", "超内存"),
        ("compile_error", "编译错误"),
        ("runtime_error", "运行错误"),
        ("system_error", "系统错误"),
    ]
    LANGUAGE_CHOICES = [
        ("c", "C"),
        ("cpp", "C++"),
        ("python", "Python 3"),
        ("java", "Java"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="提交用户")
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, verbose_name="对应题目")
    code = models.TextField(verbose_name="提交代码")
    language = models.CharField(max_length=16, choices=LANGUAGE_CHOICES, verbose_name="编程语言")
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="pending", verbose_name="评测状态")
    score = models.IntegerField(default=0, verbose_name="得分")
    run_time = models.IntegerField(null=True, verbose_name="运行时间(ms)")
    run_memory = models.IntegerField(null=True, verbose_name="运行内存(KB)")
    error_msg = models.TextField(blank=True, default="", verbose_name="错误信息")
    submit_time = models.DateTimeField(auto_now_add=True, verbose_name="提交时间")

    class Meta:
        db_table = "submission"
        verbose_name = "提交记录"
        verbose_name_plural = verbose_name
        ordering = ["-submit_time"]

    def __str__(self):
        return f"#{self.id} {self.user.username} - {self.problem.title}"
