import requests
from django.shortcuts import render


def search_pokemon(request):
    pokemon_data = None
    error = None

    query = request.GET.get("pokemon")

    if query:
        url = f"https://pokeapi.co/api/v2/pokemon/{query.lower()}"
        response = requests.get(url)

        if response.status_code == 200:
            pokemon_data = response.json()
        else:
            error = "Pokémon no encontrado. Intenta con otro nombre."

    return render(request, "index.html", {
        "pokemon": pokemon_data,
        "error": error,
    })
# ¿Qué hace este código?
# Captura lo que el usuario escribe en el formulario
# Llama a la API de PokéAPI
# Si existe, guarda los datos
# Si no existe, muestra un mensaje de error
