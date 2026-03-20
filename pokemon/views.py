from django.views import View
from django.views.generic import DetailView
import requests
from django.shortcuts import render

def pokelist(request):

    url = "https://pokeapi.co/api/v2/pokemon/?limit=10"
    response = requests.get(url)
    data = response.json()

    pokemons = []

    for pokemon in data['results']:
        id = pokemon["url"].split('/')[-2]

        image = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{id}.png"

        pokemons.append({
            "id" : id,
            "name": pokemon["name"],
            "image": image
        })

    return render(request, "list.html", {'pokemons':pokemons})


def poke_detail(request, id):
    url = f"https://pokeapi.co/api/v2/pokemon/{id}"
    response = requests.get(url)
    data = response.json()

    image = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/{id}.png"

    pokemon = {
        "id": id,
        "name": data["name"],
        "image": image,
        "weight": data["weight"],
        "height": data["height"],
        "types": [t["type"]["name"] for t in data["types"]],
        "moves": [m["move"]["name"] for m in data["moves"]],
        "abilities": [a["ability"]["name"] for a in data["abilities"]],
        }
    
    return render(request, "detail.html", {"pokemon": pokemon })


def pokemon_types(request, type):
    url = f"https://pokeapi.co/api/v2/type/{type}"
    response = requests.get(url)
    data = response.json()

    pokemons = []

    for poke in data["pokemon"]:
        pokemon = poke["pokemon"]

        poke_id = pokemon["url"].split("/")[-2]
        image = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{poke_id}.png"

        pokemons.append({
            "name": pokemon["name"],
            "id": poke_id,
            "image": image
        })

    return render(request, "types.html", {"pokemons":pokemons, "type":type})

# --------------------- VISTAS BASADAS EN CLASES ----------------------------

class PokeListView(View):
    def get(self, request):
        
        url = "https://pokeapi.co/api/v2/pokemon/?limit=10"
        response = requests.get(url)
        data = response.json()

        pokemons = []

        for pokemon in data['results']:
            id = pokemon['url'].split('/')[-2]
            image = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/showdown/{id}.gif"

            pokemons.append({
                "id" : id,
                "name" : pokemon["name"],
                "image" : image
            })

        return render(request, "list_class.html", {'pokemons':pokemons})
    

class PokeDetailView(View):
    def get(self, request, id):
        url = f"https://pokeapi.co/api/v2/pokemon/{id}"
        response = requests.get(url)
        data = response.json()

        image = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/showdown/{id}.gif"

        pokemon = {
            "id" : id,
            "name": data["name"],
            "image": image,
            "weight": data["weight"],
            "height": data["height"],
            "types": [t["type"]["name"] for t in data["types"]],
            "moves": [m["move"]["name"] for m in data["moves"]],
            "abilities": [a["ability"]["name"] for a in data["abilities"]],
            }
        
        return render(request, "detail_class.html", {"pokemon": pokemon})
    

class TypesListView(View):
    def get(self, request, type):
        url = f"https://pokeapi.co/api/v2/type/{type}/"
        response = requests.get(url)
        data = response.json()

        pokemons = []

        for poke in data["pokemon"]:
            pokemon = poke["pokemon"]

            id = pokemon['url'].split("/")[-2]
            image = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/home/{id}.png"

            pokemons.append({
                "id" : id,
                "name": pokemon["name"],
                "image":image
                })
            
        return render(request, "types_class.html", {"pokemons":pokemons, "type":type})