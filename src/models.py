from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(
        String(40), nullable=False)
    email: Mapped[str] = mapped_column(
        String(30), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(
        String(250), nullable=False)

    # 1 a N : Usuario a muchos favoritos
    favoritos: Mapped[List["Favorito"]] = relationship(
        "Favorito", back_populates="user")

    # N a N : Varios usuarios a muchos items
    items: Mapped[List["UserItem"]] = relationship(
        "UserItem", back_populates="user")

    # N a N / Varios usuarios a muchos pokemon
    pokemon: Mapped[List["UserPokemon"]] = relationship(
        "UserPokemon", back_populates="user")

    def serialize(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email
        }


class Item(db.Model):
    __tablename__ = 'item'
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(
        String(20), nullable=False)
    descripcion: Mapped[str] = mapped_column(Text, nullable=True)
    pokemon_id: Mapped[int] = mapped_column(ForeignKey('pokemon.id'))

    # 1 a 1 : Un Item a un pokemon
    pokemon: Mapped["Pokemon"] = relationship(
        "Pokemon", back_populates="items")

    # N a N : Item a muchos users (a través de user_item)
    users: Mapped[List["UserItem"]] = relationship(
        "UserItem", back_populates="item")

    def serialize(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "pokemon_id": self.pokemon_id
        }


class Pokemon(db.Model):
    __tablename__ = 'pokemon'
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(30), nullable=False)
    tipo: Mapped[str] = mapped_column(String(30), nullable=True)
    nivel: Mapped[int] = mapped_column(Integer, nullable=True)

    # Pokemon: muchos items
    items: Mapped[List["Item"]] = relationship(
        "Item", back_populates="pokemon")

    # N a N :  N Pokemons a muchos users (a través de user_pokemon)
    users: Mapped[List["UserPokemon"]] = relationship(
        "UserPokemon", back_populates="pokemon")

    # 1 a N : Un Pokemon a muchos favoritos
    favoritos: Mapped[List["Favorito"]] = relationship(
        "Favorito", back_populates="pokemon")

    def serialize(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "tipo": self.tipo,
            "nivel": self.nivel
        }


class Favorito(db.Model):
    __tablename__ = 'favorito'
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    pokemon_id: Mapped[int] = mapped_column(ForeignKey('pokemon.id'))

    # Favorito: un user
    user: Mapped["User"] = relationship(
        "User", back_populates="favoritos")

    # Favorito: un pokemon
    pokemon: Mapped["Pokemon"] = relationship(
        "Pokemon", back_populates="favoritos")

    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "pokemon_id": self.pokemon_id
        }


class UserItem(db.Model):
    __tablename__ = 'user_item'
    user_id: Mapped[int] = mapped_column(
        ForeignKey('user.id'), primary_key=True)
    item_id: Mapped[int] = mapped_column(
        ForeignKey('item.id'), primary_key=True)

    # Relación con User
    user: Mapped["User"] = relationship(
        "User", back_populates="items")

    # Relación con Item
    item: Mapped["Item"] = relationship(
        "Item", back_populates="users")

    def serialize(self):
        return {
            "user_id": self.user_id,
            "item_id": self.item_id
        }


class UserPokemon(db.Model):
    __tablename__ = 'user_pokemon'
    user_id: Mapped[int] = mapped_column(
        ForeignKey('user.id'), primary_key=True)
    pokemon_id: Mapped[int] = mapped_column(
        ForeignKey('pokemon.id'), primary_key=True)

    # Relación con User
    user: Mapped["User"] = relationship(
        "User", back_populates="pokemon")

    # Relación con Pokemon
    pokemon: Mapped["Pokemon"] = relationship(
        "Pokemon", back_populates="users")

    def serialize(self):
        return {
            "user_id": self.user_id,
            "pokemon_id": self.pokemon_id
        }
