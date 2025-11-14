
from django.urls import path
from .views import index, root_link,create_link

urlpatterns = [
    path("", index, name="home"),
    path("create/",create_link, name="create_link"),
    path("<str:slug>/", root_link, name="root_link"),
]
