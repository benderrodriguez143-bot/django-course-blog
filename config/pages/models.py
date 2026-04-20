from django.db import models
from django.db.models import DateTimeField, BooleanField
from django.template.defaultfilters import default


class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(null=True, blank=True)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Tasks(models.Model):
    title = models.CharField(max_length=200)
    completed = BooleanField(default=False)
    created_ad = DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Article(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField(max_length=5000)
    published_date = models.DateTimeField()

    def __str__(self):
        return self.title


class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"


