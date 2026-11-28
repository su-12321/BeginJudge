# Create your views here.
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from .models import Article, Image
from .serializers import ArticleListSerializer, ImageSerializer


class ArticleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Article.objects.filter(is_public=True)
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = ArticleListSerializer


class ImageViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "post"]
    serializer_class = ImageSerializer

    def get_queryset(self):
        return Image.objects.filter(uploader=self.request.user)

    def perform_create(self, serializer):
        serializer.save(uploader=self.request.user)
