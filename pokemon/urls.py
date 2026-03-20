from django.contrib import admin
from django.urls import path, include
from pokemon import views
from .views import PokeDetailView


urlpatterns = [
    path('<int:id>/', views.poke_detail, name='poke_detail'),
    path('<int:id>/class/', PokeDetailView.as_view(), name='pokedetail_clase'),
]