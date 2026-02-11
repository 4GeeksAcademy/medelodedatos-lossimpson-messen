from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, ForeignKey, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List


db = SQLAlchemy()

favorites_table = Table(
    "favorites",
    db.Model.metadata,
    Column("user_id", ForeignKey("user.id"), primary_key=True),
    Column("character_id", ForeignKey("character.id"), primary_key=True)
)

locations_table = Table(
    "locations",
    db.Model.metadata,
    Column("location_id", ForeignKey("location.id"), primary_key=True),
    Column("character_id", ForeignKey("character.id"), primary_key=True)
)

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)

    quotes: Mapped[List["Quote"]] = relationship(back_populates="user")
    favorites: Mapped[List["Character"]] = relationship(
         "Character",
         secondary=favorites_table,
         back_populates="favorited_by"
    )

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "favorites": self.favorites
            # do not serialize the password, its a security breach
        }
    
class Character(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(40), nullable=False)
    birthdate: Mapped[int] = mapped_column(nullable=False)
    occupation: Mapped[str] = mapped_column(String(40))
    location_id: Mapped[int] = mapped_column(ForeignKey("location.id"), nullable=False)
    episode_id: Mapped[int] = mapped_column(ForeignKey("episode.id"), nullable=False)
    favorited_by: Mapped[List["User"]] = relationship(
         "User",
         secondary=favorites_table,
         back_populates="favorites"
    )

    locations: Mapped[List["Location"]] = relationship(
         "Location",
         secondary=locations_table,
         back_populates="locations_in"
    )

    location: Mapped["Location"] = relationship(
         back_populates="characters"
    )

    episode: Mapped["Episode"] = relationship(
         back_populates="characters"
    )

    quotes: Mapped[List["Quote"]] = relationship(
         back_populates="character"
    )

    def serialize(self):
            return {
            "id": self.id,
            "name": self.name,
            "birthdate": self.birthdate,
            "occupation": self.occupation,
            "location_id": self.location_id,
            "episode_id": self.episode_id,
            "locations": self.location
        }

class Location(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(40), nullable=False)
    type: Mapped[str] = mapped_column(String(40), nullable=False)

    characters: Mapped[List["Character"]] = relationship(
         back_populates="location"
    )

    locations_in: Mapped[List["Character"]] = relationship(
         "Character",
         secondary=locations_table,
         back_populates="locations"
    )

    def serialize(self):
         return{
              "id": self.id,
              "name": self.name,
              "type": self.type
         }
    
class Quote(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(120), unique=True)
    character_id: Mapped[int] = mapped_column(ForeignKey("character.id"), nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)

    character: Mapped["Character"] = relationship(
         back_populates="quotes"
    )

    user: Mapped["User"] = relationship(
         back_populates="quotes"
    )

    def serialize(self):
         return{
              "id": self.id,
              "text": self.text,
              "character_id": self.character_id,
              "user_id": self.user_id
         }


class Episode(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(80), unique=True)
    season: Mapped[int] = mapped_column(nullable=False)
    episode_number: Mapped[int] = mapped_column("epsiode_number", nullable=False)

    characters: Mapped[List["Character"]] = relationship(
         back_populates="episode"
    )

    def serialize(self):
         return{
              "id": self.id,
              "title": self.title,
              "season": self.season,
              "episode_number": self.episode_number
         }