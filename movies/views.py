#from django.http import HttpResponse
from django.shortcuts import render
from movies.models import Movies

#Movies.objects.create()

# Create your views here.

def movies_list(request):
    movies = Movies.objects.all()
    print(movies)
    return render(request, "movies/movie_list.html", context={"movies": movies})

def movie_detail(request, movie_id):
    movie = Movies.objects.get(id=movie_id)
    return render(request, "movies/movie_detail.html", context={"movie": movie})

def base(request):
    return render(request, "base.html")