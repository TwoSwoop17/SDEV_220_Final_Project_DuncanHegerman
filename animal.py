"""
animal.py
Lakeshore PAWS - Pet Adoption Management System

This file defines the Animal class.
"""

# TUPLE: the valid species options. A tuple is used because this list
# should never change while the program is running.
SPECIES = ("Dog", "Cat", "Rabbit", "Bird")


class Animal:
    """One animal living at the shelter."""

    def __init__(self, animal_id, name, species, breed, age):
        self.animal_id = animal_id
        self.name = name
        self.species = species
        self.breed = breed
        self.age = age
        self.is_available = True

    def get_summary(self):
        """Return a line of text with the animal's details."""
        if self.is_available:
            status = "Available"
        else:
            status = "Adopted"

        return f"#{self.animal_id}  {self.name} - {self.species} ({self.breed}), {self.age} yr  [{status}]"

    def mark_adopted(self):
        """Mark this animal as no longer available."""
        self.is_available = False

    def to_dict(self):
        """Return the animal's details as a DICTIONARY."""
        details = {
            "animal_id": self.animal_id,
            "name": self.name,
            "species": self.species,
            "breed": self.breed,
            "age": self.age,
            "is_available": self.is_available,
        }
        return details
