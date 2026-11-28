from rest_framework import serializers
from .models import Article, Image


class ArticleListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ["id", "title", "create_time", "is_public"]


class ImageSerializer(serializers.ModelSerializer):
    url = serializers.CharField(source="file.url", read_only=True)

    class Meta:
        model = Image
        fields = ["id", "url", "description", "upload_time"]
