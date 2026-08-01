from adopter import Adopter
from adoption_record import AdoptionRecord
from animal import SPECIES, Animal

# Keep track of how many checks passed and failed.
passed = 0
failed = 0


def check(description, actual, expected):
    """Compare a result to what we expected and print PASS or FAIL."""
    global passed, failed

    if actual == expected:
        print("PASS -", description)
        passed = passed + 1
    else:
        print("FAIL -", description)
        print("       expected:", expected)
        print("       actual:  ", actual)
        failed = failed + 1


print("=" * 60)
print("TESTING THE Animal CLASS")
print("=" * 60)

max_dog = Animal(1, "Max", "Dog", "Labrador Retriever", 3)

check("Animal stores its ID", max_dog.animal_id, 1)
check("Animal stores its name", max_dog.name, "Max")
check("Animal stores its species", max_dog.species, "Dog")
check("A new animal starts out available", max_dog.is_available, True)
check("get_summary() shows the name", "Max" in max_dog.get_summary(), True)
check("get_summary() shows the status", "Available" in max_dog.get_summary(), True)

max_dog.mark_adopted()
check("mark_adopted() makes the animal unavailable", max_dog.is_available, False)
check("get_summary() now shows Adopted", "Adopted" in max_dog.get_summary(), True)

luna = Animal(2, "Luna", "Cat", "Tabby", 2)
luna_dict = luna.to_dict()
check("to_dict() returns a dictionary", type(luna_dict), dict)
check("to_dict() has the right name", luna_dict["name"], "Luna")
check("to_dict() has the right species", luna_dict["species"], "Cat")

check("SPECIES is a tuple", type(SPECIES), tuple)
check("SPECIES has 4 options", len(SPECIES), 4)

print()
print("=" * 60)
print("TESTING THE Adopter CLASS")
print("=" * 60)

maria = Adopter(1, "Maria", "Alvarez", "219-555-0142", "maria@example.com")

check("Adopter stores its ID", maria.adopter_id, 1)
check("get_full_name() joins the names", maria.get_full_name(), "Maria Alvarez")
check("A new adopter has no pets yet", maria.adopted_pets, [])
check("adopted_pets is a list", type(maria.adopted_pets), list)

maria.add_pet(1)
check("add_pet() adds one pet", maria.adopted_pets, [1])

maria.add_pet(4)
check("add_pet() adds a second pet", maria.adopted_pets, [1, 4])
check("get_summary() shows the pet count", "pets adopted: 2" in maria.get_summary(), True)

maria_dict = maria.to_dict()
check("to_dict() returns a dictionary", type(maria_dict), dict)
check("to_dict() has the right email", maria_dict["email"], "maria@example.com")

print()
print("=" * 60)
print("TESTING THE AdoptionRecord CLASS")
print("=" * 60)

buddy = Animal(3, "Buddy", "Dog", "Beagle", 5)
james = Adopter(2, "James", "Whitfield", "219-555-0177", "james@example.com")

record = AdoptionRecord(1, buddy, james, "2026-07-15")

check("Record stores its ID", record.record_id, 1)
check("Record links to the right animal", record.animal.name, "Buddy")
check("Record links to the right adopter", record.adopter.get_full_name(), "James Whitfield")
check("Record stores the date", record.adoption_date, "2026-07-15")
check("get_summary() shows the animal", "Buddy" in record.get_summary(), True)
check("get_summary() shows the adopter", "James Whitfield" in record.get_summary(), True)

# This is what the Process Adoption button does after making the record.
buddy.mark_adopted()
james.add_pet(buddy.animal_id)

check("The animal is no longer available", buddy.is_available, False)
check("The adopter's list was updated", james.adopted_pets, [3])

record_dict = record.to_dict()
check("to_dict() returns a dictionary", type(record_dict), dict)
check("to_dict() has the animal name", record_dict["animal_name"], "Buddy")
check("to_dict() has the adopter name", record_dict["adopter_name"], "James Whitfield")

print()
print("=" * 60)
print("RESULTS")
print("=" * 60)
print("Checks passed:", passed)
print("Checks failed:", failed)

if failed == 0:
    print("All checks passed.")
else:
    print("Some checks failed.")
