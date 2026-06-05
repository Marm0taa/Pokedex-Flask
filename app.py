from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)

POKEAPI_BASE = "https://pokeapi.co/api/v2"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/pokemon/<int:pokemon_id>")
def get_pokemon(pokemon_id):
    try:
        response = requests.get(f"{POKEAPI_BASE}/pokemon/{pokemon_id}")
        data = response.json()

        pokemon = {
            "id": data["id"],
            "name": data["name"].capitalize(),
            "image": data["sprites"]["other"]["official-artwork"]["front_default"],
            "types": [t["type"]["name"] for t in data["types"]],
            "height": data["height"] / 10,  # metros
            "weight": data["weight"] / 10,  # kg
            "hp": data["stats"][0]["base_stat"],
            "attack": data["stats"][1]["base_stat"],
            "defense": data["stats"][2]["base_stat"],
            "speed": data["stats"][5]["base_stat"],
        }
        return jsonify(pokemon)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/pokemons")
def get_pokemons():
    try:
        response = requests.get(f"{POKEAPI_BASE}/pokemon?limit=20&offset=0")
        data = response.json()
        pokemons = []

        for i, p in enumerate(data["results"], start=1):
            pokemons.append({
                "id": i,
                "name": p["name"].capitalize(),
                "image": f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/{i}.png"
            })

        return jsonify(pokemons)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)