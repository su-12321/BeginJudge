from rest_framework import serializers
from .models import Problem, ProblemSet  # , ProblemSetItem


class ProblemListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Problem
        fields = ["id", "title", "difficulty", "create_time", "is_public"]


class ProblemDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Problem
        fields = [
            "id", "title", "description", "input_desc", "output_desc",
            "difficulty", "time_limit", "memory_limit", "create_time"
        ]


class ProblemSetListSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProblemSet
        fields = ["id", "title", "description", "create_time", "is_public"]
