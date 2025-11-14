
from django.urls import path
from .views import index, about, movie_detail

urlpatterns = [
    path("", index, name="home"),
    path("about/", about, name="about"),
    path("movie/<int:pk>/", movie_detail, name="movie_detail"),
]
