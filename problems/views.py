# Create your views here.
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAdminUser
# from rest_framework.response import Response
from .models import Problem, ProblemSet
from problems.serializers import (
    ProblemListSerializer, ProblemDetailSerializer, ProblemSetListSerializer
)


class ProblemViewSet(viewsets.ReadOnlyModelViewSet):
    """题目列表与详情，公开题目所有人可读，管理后台维护数据"""
    queryset = Problem.objects.filter(is_public=True)
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_serializer_class(self):
        if self.action == "list":
            return ProblemListSerializer
        return ProblemDetailSerializer


class ProblemSetViewSet(viewsets.ReadOnlyModelViewSet):
    """题单列表与详情"""
    queryset = ProblemSet.objects.filter(is_public=True)
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = ProblemSetListSerializer
