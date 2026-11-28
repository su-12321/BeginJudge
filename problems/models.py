# Create your models here.
from django.db import models
from django.conf import settings


class Problem(models.Model):
    DIFFICULTY_CHOICES = [
        ("easy", "简单"),
        ("medium", "中等"),
        ("hard", "困难"),
    ]
    title = models.CharField(max_length=128, verbose_name="题目标题")
    description = models.TextField(verbose_name="题目描述")
    input_desc = models.TextField(verbose_name="输入说明")
    output_desc = models.TextField(verbose_name="输出说明")
    difficulty = models.CharField(max_length=16, choices=DIFFICULTY_CHOICES, verbose_name="难度")
    time_limit = models.IntegerField(default=1000, verbose_name="时间限制(ms)")
    memory_limit = models.IntegerField(default=128, verbose_name="内存限制(MB)")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    update_time = models.DateTimeField(auto_now=True, verbose_name="更新时间")
    is_public = models.BooleanField(default=True, verbose_name="是否公开")

    class Meta:
        db_table = "problem"
        verbose_name = "题目"
        verbose_name_plural = verbose_name
        ordering = ["-id"]

    def __str__(self):
        return self.title


class TestCase(models.Model):
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, related_name="test_cases")
    input_data = models.TextField(verbose_name="输入数据")
    output_data = models.TextField(verbose_name="输出数据")
    is_sample = models.BooleanField(default=False, verbose_name="是否样例")
    score = models.IntegerField(default=10, verbose_name="分值")

    class Meta:
        db_table = "test_case"
        verbose_name = "测试用例"
        verbose_name_plural = verbose_name


class ProblemSet(models.Model):
    title = models.CharField(max_length=128, verbose_name="题单标题")
    description = models.TextField(blank=True, verbose_name="题单描述")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    is_public = models.BooleanField(default=True, verbose_name="是否公开")

    class Meta:
        db_table = "problem_set"
        verbose_name = "题单"
        verbose_name_plural = verbose_name
        ordering = ["-id"]

    def __str__(self):
        return self.title


class ProblemSetItem(models.Model):
    problem_set = models.ForeignKey(ProblemSet, on_delete=models.CASCADE, related_name="items")
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE)
    order = models.IntegerField(default=0, verbose_name="排序")

    class Meta:
        db_table = "problem_set_item"
        verbose_name = "题单题目"
        verbose_name_plural = verbose_name
        ordering = ["order", "id"]
