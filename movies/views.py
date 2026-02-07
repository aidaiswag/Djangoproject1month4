from django.http import HttpResponse
from django.shortcuts import render
from movies.models import Movies

#Movies.objects.create()

# Create your views here.
def index(request):
    return HttpResponse("Hello world! You're at the movies index.")

def movies_list(request):
    movies = Movies.objects.all()
    print(movies)
    return render(request, "movies_list.html", context={"movies": movies})