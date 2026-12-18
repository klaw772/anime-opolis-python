from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

animeData = [
  {
    "id": 1,
    "name": "Naruto Shippuden",
    "numberOfEps": 500,
    "genre": "adventure",
  },
  {
    "id": 2,
    "name": "Avatar The Last Airbender",
    "numberOfEps": 61,
    "genre": "action",
  },
  {
    "id": 3,
    "name": "Haikyu!!",
    "numberOfEps": 85,
    "genre": "sports",
  },
  {
    "id": 4,
    "name": "Dragon Ball Z",
    "numberOfEps": 291,
    "genre": "adventure",
  },
  {
    "id": 5,
    "name": "Sailor Moon",
    "numberOfEps": 200,
    "genre": "fantasy",
  },
  {
    "id": 6,
    "name": "One Piece",
    "numberOfEps": 1085,
    "genre": "adventure",
  },
  {
    "id": 7,
    "name": "Hunter x Hunter",
    "numberOfEps": 148,
    "genre": "adventure",
  },
  {
    "id": 8,
    "name": "Hajime no Ippo",
    "numberOfEps": 75,
    "genre": "sports",
  },
]

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/animes")
def animes():
    return jsonify(animeData)