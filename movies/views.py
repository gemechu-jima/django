from django.shortcuts import render, get_object_or_404
from .models import Movie
# Create your views here.

def index(request):
    movies = Movie.objects.all()
    context= {
        'title': 'Home Page',
        'welcome_message': 'Welcome to the Movie Database!',
        'movies': movies
    }
    return render(request, 'movies/index.html', context)


def about(request):
    return render(request, 'movies/about.html')


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    context = {
        'movie': movie
    }
    return render(request, 'movies/movie_detail.html', context)