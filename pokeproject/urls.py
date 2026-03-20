"""
URL configuration for pokeproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.urls import path, include
from pokemon import views
from pokemon.views import PokeListView, TypesListView


urlpatterns = [
    path('', views.pokelist, name='pokelist'),
    path('pokemon/', include('pokemon.urls')),
    path('type/<str:type>/', views.pokemon_types, name='pokemon_types'),
    path('admin/', admin.site.urls),

    # Vistas basadas en clase
    path('pokemon-class/', PokeListView.as_view(), name='pokelist_class'),
    path('type-class/<str:type>/', TypesListView.as_view(), name='types_class'),
]

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns