"""
adopter.py
Lakeshore PAWS - Pet Adoption Management System

This file defines the Adopter class.
"""


class Adopter:
    """A person who wants to adopt a pet."""

    def __init__(self, adopter_id, first_name, last_name, phone, email):
        self.adopter_id = adopter_id
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone
        self.email = email

        # LIST: gets longer each time this person adopts an animal.
        self.adopted_pets = []

    def get_full_name(self):
        """Return the first and last name joined together."""
        return self.first_name + " " + self.last_name

    def get_summary(self):
        """Return a line of text with the adopter's contact details."""
        pet_count = len(self.adopted_pets)
        return f"#{self.adopter_id}  {self.get_full_name()} | {self.phone} | {self.email} | pets adopted: {pet_count}"

    def add_pet(self, animal_id):
        """Add an animal's ID to this adopter's list of pets."""
        self.adopted_pets.append(animal_id)

    def to_dict(self):
        """Return the adopter's details as a DICTIONARY."""
        details = {
            "adopter_id": self.adopter_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "phone": self.phone,
            "email": self.email,
            "adopted_pets": self.adopted_pets,
        }
        return details
