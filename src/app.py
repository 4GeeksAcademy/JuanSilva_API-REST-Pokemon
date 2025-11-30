"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
import os
from flask import Flask, request, jsonify, url_for
from flask_migrate import Migrate
from flask_swagger import swagger
from flask_cors import CORS
from utils import APIException, generate_sitemap
from admin import setup_admin
from models import db, User, Pokemon, Item, Favorito


app = Flask(__name__)
app.url_map.strict_slashes = False

db_url = os.getenv("DATABASE_URL")
if db_url is not None:
    app.config['SQLALCHEMY_DATABASE_URI'] = db_url.replace(
        "postgres://", "postgresql://")
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:////tmp/test.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

MIGRATE = Migrate(app, db)
db.init_app(app)
CORS(app)
setup_admin(app)

# Handle/serialize errors like a JSON object


@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code

# generate sitemap with all your endpoints


@app.route('/')
def sitemap():
    return generate_sitemap(app)


# ENDPOINTS DE POKEMON

# [GET] /pokemon - Listar todos los Pokemon
@app.route('/pokemon', methods=['GET'])
def get_all_pokemon():
    try:
        # Consultar todos los Pokemon en la base de datos
        pokemons = Pokemon.query.all()

        # Serializar cada Pokemon y crear una lista
        pokemons_serializados = [pokemon.serialize() for pokemon in pokemons]

        # Retornar la lista en formato JSON
        return jsonify(pokemons_serializados), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# [GET] /pokemon/<int:pokemon_id> - Obtener un Pokemon por ID
@app.route('/pokemon/<int:pokemon_id>', methods=['GET'])
def get_pokemon_by_id(pokemon_id):
    try:
        # Buscar el Pokemon por ID
        pokemon = Pokemon.query.get(pokemon_id)

        # Si no existe, devolver error 404
        if pokemon is None:
            return jsonify({"error": "Pokemon no encontrado"}), 404

        # Retornar el Pokemon serializado
        return jsonify(pokemon.serialize()), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ENDPOINTS DE ITEMS

# [GET] /item - Listar todos los Items
@app.route('/item', methods=['GET'])
def get_all_items():
    try:
        # Consultar todos los Items en la base de datos
        items = Item.query.all()

        # Serializar cada Item y crear una lista
        items_serializados = [item.serialize() for item in items]

        # Retornar la lista en formato JSON
        return jsonify(items_serializados), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# [GET] /item/<int:item_id> - Obtener un Item por ID
@app.route('/item/<int:item_id>', methods=['GET'])
def get_item_by_id(item_id):
    """
    Obtiene un Item específico según su ID
    """
    try:
        # Buscar el Item por ID
        item = Item.query.get(item_id)

        # Si no existe, devolver error 404
        if item is None:
            return jsonify({"error": "Item no encontrado"}), 404

        # Retornar el Item serializado
        return jsonify(item.serialize()), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ENDPOINTS DE USUARIOS

# [GET] /users - Listar todos los usuarios
@app.route('/users', methods=['GET'])
def get_all_users():
    """
    Obtiene todos los usuarios registrados
    (sin mostrar la contraseña por seguridad)
    """
    try:
        # Consultar todos los usuarios
        users = User.query.all()

        # Serializar cada usuario
        users_serializados = [user.serialize() for user in users]

        # Retornar la lista en formato JSON
        return jsonify(users_serializados), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# [GET] /users/favorites - Obtener favoritos del usuario actual
@app.route('/users/favorites', methods=['GET'])
def get_user_favorites():
    try:
        # Obtener el user_id desde los parámetros de la URL
        user_id = request.args.get('user_id', type=int)

        # Validar que se envió el user_id
        if user_id is None:
            return jsonify({
                "error": "Debes proporcionar un user_id como parámetro. Ejemplo: user_id=1"
            }), 400

        # Verificar que el usuario existe
        user = User.query.get(user_id)
        if user is None:
            return jsonify({"error": "Usuario no encontrado"}), 404

        # Obtener todos los favoritos del usuario
        favoritos = Favorito.query.filter_by(user_id=user_id).all()

        # Crear una lista con la información de cada Pokemon favorito
        favoritos_serializados = []
        for favorito in favoritos:
            # Obtener el Pokemon asociado al favorito
            pokemon = Pokemon.query.get(favorito.pokemon_id)
            if pokemon:
                favoritos_serializados.append({
                    "favorito_id": favorito.id,
                    "pokemon": pokemon.serialize()
                })

        # Retornar la lista de favoritos
        return jsonify(favoritos_serializados), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ENDPOINTS DE FAVORITOS

# [POST] /favorite/pokemon/<int:pokemon_id> - Añadir Pokemon a favoritos
@app.route('/favorite/pokemon/<int:pokemon_id>', methods=['POST'])
def add_favorite_pokemon(pokemon_id):
    try:
        # Obtener el user_id del body JSON
        body = request.get_json()

        if body is None or 'user_id' not in body:
            return jsonify({
                "error": "Debes enviar un JSON con user_id. Ejemplo: {'user_id': 1}"
            }), 400

        user_id = body['user_id']

        # Verificar que el usuario existe
        user = User.query.get(user_id)
        if user is None:
            return jsonify({"error": "Usuario no encontrado"}), 404

        # Verificar que el Pokemon existe
        pokemon = Pokemon.query.get(pokemon_id)
        if pokemon is None:
            return jsonify({"error": "Pokemon no encontrado"}), 404

        # Verificar que el favorito no existe ya
        favorito_existente = Favorito.query.filter_by(
            user_id=user_id,
            pokemon_id=pokemon_id
        ).first()

        if favorito_existente:
            return jsonify({
                "mensaje": "Este Pokemon ya está en tus favoritos"
            }), 400

        # Crear el nuevo favorito
        nuevo_favorito = Favorito(
            user_id=user_id,
            pokemon_id=pokemon_id
        )

        # Guardar en la base de datos
        db.session.add(nuevo_favorito)
        db.session.commit()

        # Retornar confirmación
        return jsonify({
            "mensaje": "Pokemon añadido a favoritos exitosamente",
            "favorito": nuevo_favorito.serialize()
        }), 201

    except Exception as e:
        # Si hay error, hacer rollback de la transacción
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# [DELETE] /favorite/pokemon/<int:pokemon_id> - Eliminar Pokemon de favoritos
@app.route('/favorite/pokemon/<int:pokemon_id>', methods=['DELETE'])
def delete_favorite_pokemon(pokemon_id):
    try:
        # Obtener el user_id desde los parámetros de la URL
        user_id = request.args.get('user_id', type=int)

        # Validar que se envió el user_id
        if user_id is None:
            return jsonify({
                "error": "Debes proporcionar un user_id como parámetro. Ejemplo: ?user_id=1"
            }), 400

        # Verificar que el usuario existe
        user = User.query.get(user_id)
        if user is None:
            return jsonify({"error": "Usuario no encontrado"}), 404

        # Buscar el favorito
        favorito = Favorito.query.filter_by(
            user_id=user_id,
            pokemon_id=pokemon_id
        ).first()

        # Si no existe el favorito, devolver error
        if favorito is None:
            return jsonify({
                "error": "Este Pokemon no está en tus favoritos"
            }), 404

        # Eliminar el favorito de la base de datos
        db.session.delete(favorito)
        db.session.commit()

        # Retornar confirmación
        return jsonify({
            "mensaje": "Pokemon eliminado de favoritos exitosamente"
        }), 200

    except Exception as e:
        # Si hay error, hacer rollback de la transacción
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# this only runs if `$ python src/app.py` is executed
if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=False)
