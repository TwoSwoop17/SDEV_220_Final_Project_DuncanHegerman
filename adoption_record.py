"""
adoption_record.py
Lakeshore PAWS - Pet Adoption Management System

This file defines the AdoptionRecord class, which links one Animal
to one Adopter.
"""


class AdoptionRecord:
    """One completed adoption: an animal, an adopter, and a date."""

    def __init__(self, record_id, animal, adopter, adoption_date):
        self.record_id = record_id
        self.animal = animal
        self.adopter = adopter
        self.adoption_date = adoption_date

    def get_summary(self):
        """Return a one-line summary of this adoption."""
        animal_name = self.animal.name
        species = self.animal.species
        adopter_name = self.adopter.get_full_name()

        return f"[{self.adoption_date}] Record #{self.record_id}: {animal_name} ({species}) adopted by {adopter_name}"

    def to_dict(self):
        """Return the adoption details as a DICTIONARY."""
        details = {
            "record_id": self.record_id,
            "adoption_date": self.adoption_date,
            "animal_id": self.animal.animal_id,
            "animal_name": self.animal.name,
            "adopter_id": self.adopter.adopter_id,
            "adopter_name": self.adopter.get_full_name(),
        }
        return details
