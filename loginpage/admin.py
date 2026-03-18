# from django.contrib import admin

# # Register your models here.
# from .models import credentials
# admin.site.register(credentials)

from django.contrib import admin
from .models import credentials, Profile, Post, Tag

# 1. Your existing config for Credentials
@admin.register(credentials)
class CredentialsAdmin(admin.ModelAdmin):
    readonly_fields = ('created_at', 'updated_at')
    list_display = ('user_name', 'email') # Makes the list view cleaner

# 2. Config for Profile
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'bio')

# 3. Config for Posts
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author') # Helps you see who wrote what at a glance

# 4. Config for Tags
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    # This makes selecting posts much easier than a standard list
    filter_horizontal = ('posts',)
