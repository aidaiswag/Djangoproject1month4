from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name}"
    
class Genres(models.Model):
    name = models.CharField(max_length=250)    
    
    def __str__(self):
        return self.name

class Movies(models.Model):
    image = models.ImageField(null=True, blank=True, upload_to="movies/")
    name = models.CharField(max_length=250)
    genre = models.CharField(max_length=250, null=True)
    rating = models.IntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    genres =models.ManyToManyField(Genres, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return self.name