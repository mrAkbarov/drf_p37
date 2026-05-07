from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.db.models import Count
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Post
from .serializers import PostSerializer
from .permissions import IsAuthorOrAdminOrReadOnly


class PostViewSet(viewsets.ModelViewSet):
    serializer_class = PostSerializer
    permission_classes = [IsAuthorOrAdminOrReadOnly]

    def get_queryset(self):
        user = self.request.user

        return Post.objects.annotate(
            likes_count=Count('likes')
        ).select_related('author')

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
        serializer.save()

class CustomTokenObtainPairView(TokenObtainPairView):
    pass