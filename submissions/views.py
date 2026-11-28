# Create your views here.
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Submission
from .serializers import (
    SubmissionCreateSerializer, SubmissionListSerializer, SubmissionDetailSerializer
)
from .tasks import judge_submission


class SubmissionViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "post"]

    def get_queryset(self):
        return Submission.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action == "create":
            return SubmissionCreateSerializer
        if self.action == "list":
            return SubmissionListSerializer
        return SubmissionDetailSerializer

    def perform_create(self, serializer):
        submission = serializer.save(user=self.request.user)
        # 提交后立即送入评测队列
        judge_submission.delay(submission.id)
