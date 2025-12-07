from django.contrib import admin
from django.urls import path
from pokedex.views import search_pokemon

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", search_pokemon, name="home"),
]
