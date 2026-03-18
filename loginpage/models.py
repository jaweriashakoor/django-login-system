from django.db import models

# Create your models here.
class credentials(models.Model):
    user_name=models.CharField(max_length=200)
    email=models.EmailField(max_length=400)
    password=models.TextField()
    pic=models.ImageField(upload_to='profile_images/', null=True, blank=True)
    is_student = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    go_to = models.URLField(max_length=200)
    age = models.PositiveIntegerField()

# 1. OneToOne: Every user gets one profile
class Profile(models.Model):
    user = models.OneToOneField(credentials, on_delete=models.CASCADE)
    bio = models.TextField()

# 2. ForeignKey: One user, many posts
class Post(models.Model):
    author = models.ForeignKey(credentials, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    
# 3. ManyToMany: Many posts can share many tags
class Tag(models.Model):
    name = models.CharField(max_length=50)
    posts = models.ManyToManyField(Post)