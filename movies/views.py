from django.http import HttpResponse
from django.shortcuts import render, redirect

from movies.forms import CreateMovieForm
from movies.models import Movies, Category

from django.contrib.auth.decorators import login_required


#Movies.objects.create()

# Create your views here.

@login_required(login_url="/login/")
def movies_list(request):
    if request.method == "GET":
        movies = Movies.objects.all()
        category_id = request.GET.get("category_id")
        if category_id:
           movies = Movies.objects.filter(category_id=category_id)
        return render(
            request, "movies/movie_list.html", context={"movies": movies}
        )

@login_required(login_url="/login/")
def movie_detail(request, movie_id):
     if request.method == "GET":
        movie = Movies.objects.get(id=movie_id)
        return render(request, "movies/movie_detail.html", context={"movie": movie})

@login_required(login_url="/login/")     
def movie_create(request):
    if request.method == "GET":
        forms = CreateMovieForm()
        return render(request, "movies/movie_create.html", context={"forms": forms})  
    elif request.method == "POST":
        forms = CreateMovieForm(request.POST, request.FILES)
        if forms.is_valid():
            Movies.objects.create(
                name=forms.cleaned_data.get("name"),
                genre=forms.cleaned_data.get("genre"),
                image=forms.cleaned_data.get("image"),
                rating =forms.cleaned_data.get("rating")
            )
            return redirect("/movies/")
        return HttpResponse("Error")
       

def base(request):
     if request.method == "GET":
        categories = Category.objects.all()
        return render(request, "base.html", context={"categories": categories})

