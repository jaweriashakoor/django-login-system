from rest_framework import serializers
from .models import credentials, Profile, Post, Tag

# --- 1. SIMPLE SERIALIZER (Manual) ---
# We use this for Tag because it's simple
class TagSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=50)

    def create(self, validated_data):
        return Tag.objects.create(**validated_data)

# --- 2. MODEL SERIALIZER (Automatic IDs) ---
# We use this for Profile to link it to the user by ID
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'bio']

# --- 3. HYPERLINKED SERIALIZER (Automatic URLs) ---
# We use this for Credentials and Post so we can click links in the API
class CredentialsSerializer(serializers.HyperlinkedModelSerializer):
    # This will show a URL for the profile instead of just an ID
    profile = serializers.HyperlinkedRelatedField(
        view_name='profile-detail', 
        read_only=True
    )

    class Meta:
        model = credentials
        fields = ['url', 'user_name', 'email', 'profile']

class PostSerializer(serializers.HyperlinkedModelSerializer):
    # Author will be a clickable URL
    author = serializers.HyperlinkedRelatedField(
        view_name='credentials-detail',
        read_only=True
    )

    class Meta:
        model = Post
        fields = ['url', 'title', 'content', 'author']