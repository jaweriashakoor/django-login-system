from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CredentialsViewSet, ProfileViewSet, PostViewSet, TagViewSet

# The router automatically creates the URL patterns for our ViewSets
router = DefaultRouter()
router.register(r'users', CredentialsViewSet)
router.register(r'profiles', ProfileViewSet)
router.register(r'posts', PostViewSet)
router.register(r'tags', TagViewSet)

urlpatterns = [
    path('', include(router.urls)),
]