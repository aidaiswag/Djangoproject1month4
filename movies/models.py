from django.db import models

# Create your models here.
class Movies(models.Model):
    name = models.CharField(max_length=250)
    genre = models.TextField(max_length=250)
    rating = models.IntegerField(default=0)