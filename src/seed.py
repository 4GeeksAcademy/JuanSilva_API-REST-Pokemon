from app import app, db
from models import User, Pokemon, Item

with app.app_context():
    # Limpiar tablas (opcional)
    db.drop_all()
    db.create_all()

    # Crear usuarios
    user1 = User(nombre="Ash Ketchum", email="ash@pokemon.com",
                 password="pikachu123")
    user2 = User(nombre="Misty", email="misty@pokemon.com",
                 password="staryu123")
    user3 = User(nombre="Brock", email="brock@pokemon.com", password="onix123")
    db.session.add_all([user1, user2, user3])

    # Crear Pokemon - Primera generación (29 Pokemon en total)
    pokemon_list = [
        # Iniciales y evoluciones
        Pokemon(nombre="Pikachu", tipo="Eléctrico", nivel=25),
        Pokemon(nombre="Raichu", tipo="Eléctrico", nivel=40),
        Pokemon(nombre="Charizard", tipo="Fuego", nivel=50),
        Pokemon(nombre="Bulbasaur", tipo="Planta", nivel=15),
        Pokemon(nombre="Ivysaur", tipo="Planta", nivel=28),
        Pokemon(nombre="Venusaur", tipo="Planta", nivel=45),
        Pokemon(nombre="Squirtle", tipo="Agua", nivel=18),
        Pokemon(nombre="Wartortle", tipo="Agua", nivel=30),
        Pokemon(nombre="Blastoise", tipo="Agua", nivel=48),

        # Pokemon tipo Fuego
        Pokemon(nombre="Charmander", tipo="Fuego", nivel=12),
        Pokemon(nombre="Charmeleon", tipo="Fuego", nivel=32),
        Pokemon(nombre="Vulpix", tipo="Fuego", nivel=20),
        Pokemon(nombre="Ninetales", tipo="Fuego", nivel=38),
        Pokemon(nombre="Growlithe", tipo="Fuego", nivel=22),
        Pokemon(nombre="Arcanine", tipo="Fuego", nivel=42),

        # Pokemon tipo Agua
        Pokemon(nombre="Psyduck", tipo="Agua", nivel=16),
        Pokemon(nombre="Golduck", tipo="Agua", nivel=35),
        Pokemon(nombre="Poliwag", tipo="Agua", nivel=10),
        Pokemon(nombre="Poliwhirl", tipo="Agua", nivel=25),
        Pokemon(nombre="Staryu", tipo="Agua", nivel=20),
        Pokemon(nombre="Starmie", tipo="Agua", nivel=38),

        # Pokemon tipo Eléctrico
        Pokemon(nombre="Magnemite", tipo="Eléctrico", nivel=14),
        Pokemon(nombre="Magneton", tipo="Eléctrico", nivel=35),
        Pokemon(nombre="Voltorb", tipo="Eléctrico", nivel=12),
        Pokemon(nombre="Electrode", tipo="Eléctrico", nivel=30),

        # Pokemon tipo Psíquico
        Pokemon(nombre="Abra", tipo="Psíquico", nivel=8),
        Pokemon(nombre="Kadabra", tipo="Psíquico", nivel=28),
        Pokemon(nombre="Alakazam", tipo="Psíquico", nivel=45),

        # Pokemon legendarios
        Pokemon(nombre="Mewtwo", tipo="Psíquico", nivel=70)
    ]

    db.session.add_all(pokemon_list)

    # Guardar Pokemon primero para obtener sus IDs
    db.session.commit()

    # Crear Items variados
    items_list = [
        # Pociones
        Item(nombre="Poción", descripcion="Cura 20 HP", pokemon_id=1),
        Item(nombre="Super Poción", descripcion="Cura 50 HP", pokemon_id=3),
        Item(nombre="Hiper Poción", descripcion="Cura 200 HP", pokemon_id=29),
        Item(nombre="Poción Máxima", descripcion="Cura todos los HP", pokemon_id=9),

        # Pokébolas
        Item(nombre="Pokébola", descripcion="Captura Pokemon", pokemon_id=4),
        Item(nombre="Super Ball",
             descripcion="Mayor probabilidad de captura", pokemon_id=7),
        Item(nombre="Ultra Ball",
             descripcion="Alta probabilidad de captura", pokemon_id=15),
        Item(nombre="Master Ball", descripcion="Captura garantizada", pokemon_id=29),

        # Objetos especiales
        Item(nombre="Revivir", descripcion="Revive un Pokemon debilitado", pokemon_id=5),
        Item(nombre="Antídoto", descripcion="Cura envenenamiento", pokemon_id=10),
        Item(nombre="Despertar", descripcion="Cura sueño", pokemon_id=12),
        Item(nombre="Antiquemar", descripcion="Cura quemaduras", pokemon_id=13),
        Item(nombre="Piedra Trueno",
             descripcion="Evoluciona Pokemon eléctricos", pokemon_id=1),
        Item(nombre="Piedra Fuego",
             descripcion="Evoluciona Pokemon de fuego", pokemon_id=12),
        Item(nombre="Piedra Agua",
             descripcion="Evoluciona Pokemon de agua", pokemon_id=20),

        # Objetos de combate
        Item(nombre="Ataque X", descripcion="Aumenta ataque en combate", pokemon_id=3),
        Item(nombre="Defensa X",
             descripcion="Aumenta defensa en combate", pokemon_id=9),
        Item(nombre="Velocidad X",
             descripcion="Aumenta velocidad en combate", pokemon_id=2),
        Item(nombre="Especial X",
             descripcion="Aumenta ataque especial", pokemon_id=26),
        Item(nombre="Precisión X", descripcion="Aumenta precisión", pokemon_id=8)
    ]

    db.session.add_all(items_list)

    db.session.commit()

    print("=" * 50)
    print("Datos de prueba creados exitosamente")
    print("=" * 50)
    print(f"Usuarios creados: {User.query.count()}")
    print(f"Pokemon creados: {Pokemon.query.count()}")
    print(f"Items creados: {Item.query.count()}")
    print("=" * 50)
    print("\n Lista de Pokemon por tipo:")

    # Mostrar Pokemon por tipo
    tipos = ["Fuego", "Agua", "Planta", "Eléctrico", "Psíquico"]
    for tipo in tipos:
        count = Pokemon.query.filter_by(tipo=tipo).count()
        print(f"  • {tipo}: {count} Pokemon")

    print("\n🎮 ¡Listo para probar tu API Pokemon!")
    print("=" * 50)
