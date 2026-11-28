from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ArticleViewSet, ImageViewSet

router = DefaultRouter()
router.register(r"articles", ArticleViewSet, basename="article")
router.register(r"images", ImageViewSet, basename="image")

urlpatterns = [
    path("", include(router.urls)),
]
