from django.db import models
from django.contrib.auth.models import User


class Task(models.Model):


    PRIORITY_CHOICES = [
        (1, 'low'),
        (2, 'medium'),
        (3, 'high'),

        ]
    title = models.CharField(max_length=200)
    description = models.TextField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    deadline = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    priority = models.IntegerField(
    choices= PRIORITY_CHOICES,
    default= 2)


    def __str__(self):
        return self.title
