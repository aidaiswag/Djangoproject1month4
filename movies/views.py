#from django.http import HttpResponse
from django.shortcuts import render, redirect
from movies.models import Movies, Category

#Movies.objects.create()

# Create your views here.

def movies_list(request):
    if request.method == "GET":
        movies = Movies.objects.all()
        category_id = request.GET.get("category_id")
        if category_id:
           movies = Movies.objects.filter(category_id=category_id)
        return render(
            request, "movies/movie_list.html", context={"movies": movies}
        )

def movie_detail(request, movie_id):
     if request.method == "GET":
        movie = Movies.objects.get(id=movie_id)
        return render(request, "movies/movie_detail.html", context={"movie": movie})
     
def movie_create(request):
    if request.method == "GET":
        return render(request, "movies/movie_create.html")  
    elif request.method == "POST":
        print(request.POST)
        Movies.objects.create(
            name=request.POST.get("name"),
            genre=request.POST.get("genre"),
        )
        return redirect("/movies/")
       

def base(request):
     if request.method == "GET":
        categories = Category.objects.all()
        return render(request, "base.html", context={"categories": categories})

