from django.core.cache import cache
from rest_framework import generics, permissions
from django.contrib.auth.models import User

from .models import Bounty
from .serializers import BountySerializer
from .auth_serializers import RegisterSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class BountyListCreateView(generics.ListCreateAPIView):
    serializer_class = BountySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Bounty.objects.filter(owner=self.request.user)

    def list(self, request, *args, **kwargs):
        cache_key = f"bounties_{request.user.id}"
        data = cache.get(cache_key)

        if data is None:
            queryset = self.get_queryset()
            serializer = self.get_serializer(queryset, many=True)
            data = serializer.data
            cache.set(cache_key, data, timeout=60)

        from rest_framework.response import Response
        return Response(data)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
        cache.delete(f"bounties_{self.request.user.id}")


class BountyDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BountySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Bounty.objects.filter(owner=self.request.user)

    def perform_update(self, serializer):
        serializer.save()
        cache.delete(f"bounties_{self.request.user.id}")

    def perform_destroy(self, instance):
        instance.delete()
        cache.delete(f"bounties_{self.request.user.id}")
