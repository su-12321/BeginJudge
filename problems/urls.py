from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProblemViewSet, ProblemSetViewSet

router = DefaultRouter()
router.register(r"", ProblemViewSet, basename="problem")
router.register(r"sets", ProblemSetViewSet, basename="problem_set")

urlpatterns = [
    path("", include(router.urls)),
]
