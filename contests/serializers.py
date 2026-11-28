# serializers
from rest_framework import serializers
from .models import Contest


class ContestListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contest
        fields = ["id", "title", "start_time", "end_time", "is_public"]
