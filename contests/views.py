# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Contest
from .serializers import ContestListSerializer


class ContestViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Contest.objects.filter(is_public=True)
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = ContestListSerializer
