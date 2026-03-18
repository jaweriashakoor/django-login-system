from rest_framework import viewsets
from .models import credentials, Profile, Post, Tag
from .serializers import CredentialsSerializer, ProfileSerializer, PostSerializer, TagSerializer

class CredentialsViewSet(viewsets.ModelViewSet):
    queryset = credentials.objects.all()
    serializer_class = CredentialsSerializer

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer