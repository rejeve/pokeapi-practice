from django.contrib import admin
from django.urls import path, include
from pokemon import views


urlpatterns = [
    path('<int:id>/', views.poke_detail, name='poke_detail'),
]