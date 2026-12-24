from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=100)
    slug=models.SlugField(max_length=100,unique=True)
    def __str__(self):
        return self.name
    
class Tag(models.Model):
    name=models.CharField(max_length=100)
    slug=models.SlugField(max_length=100,unique=True)
    def __str__(self):
        return self.name

class Post(models.Model):
    STATUS_CHOICES=[
        ("draft","Draft"),
        ("published","Published"),
    ]
    title=models.CharField(max_length=200)
    slug=models.SlugField(max_length=200,unique=True)
    body=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    status=models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    category=models.ForeignKey(Category,on_delete=models.SET_NULL,blank=True,null=True)
    tags=models.ManyToManyField(Tag,blank=True)
    def __str__(self):
        return self.title

class Comment(models.Model):
    post=models.ForeignKey(Post,on_delete=models.CASCADE,related_name="comments")
    name=models.CharField(max_length=1000)
    body=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    is_active=models.BooleanField(default=True)
    def __str__(self):
       return f"Comment by {self.name} on {self.post.title}"

     