from django.db import models

from django.contrib.auth.models import User


class Tag(models.Model):
    name=models.CharField(max_length=100)
    def __str__(self):
        return self.name


class Article(models.Model):
    title=models.CharField(max_length=255)
    slug=models.SlugField(unique=True)
    context=models.TextField()
    tags=models.ManyToManyField(Tag, blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    author=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.title



