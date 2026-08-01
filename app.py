import tkinter as tk
from array import array
from datetime import date
from tkinter import messagebox, ttk

from adopter import Adopter
from adoption_record import AdoptionRecord
from animal import SPECIES, Animal


class ShelterApp:
    """The main window for the Pet Adoption Management System."""

    def __init__(self, root, load_samples=True):
        self.root = root
        self.root.title("Lakeshore PAWS - Pet Adoption Management System")
        self.root.geometry("800x600")

        # LISTS: the master records for this session.
        self.animals = []
        self.adopters = []
        self.adoption_records = []

    
        self.animal_choices = {}
        self.adopter_choices = {}

        self.build_window()

        if load_samples:
            self.load_sample_data()

        self.refresh_all()

     
    def build_window(self):
        title = tk.Label(
            self.root,
            text="Lakeshore PAWS - Pet Adoption Management System",
            font=("Helvetica", 15, "bold"),
            pady=8,
        )
        title.pack(fill="x")

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=5)

        self.animals_tab = ttk.Frame(self.notebook)
        self.adopters_tab = ttk.Frame(self.notebook)
        self.adoptions_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.animals_tab, text="Animals")
        self.notebook.add(self.adopters_tab, text="Adopters")
        self.notebook.add(self.adoptions_tab, text="Adoptions")

        self.build_animals_tab()
        self.build_adopters_tab()
        self.build_adoptions_tab()

        self.status = tk.Label(self.root, text="Ready.", anchor="w", relief="sunken", padx=8)
        self.status.pack(fill="x", side="bottom")

    def build_animals_tab(self):
        form = ttk.LabelFrame(self.animals_tab, text="Add a New Animal")
        form.pack(fill="x", padx=10, pady=10)

        name_label = ttk.Label(form, text="Name:")
        name_label.grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.animal_name = ttk.Entry(form, width=22)
        self.animal_name.grid(row=0, column=1, padx=5, pady=5)

        species_label = ttk.Label(form, text="Species:")
        species_label.grid(row=0, column=2, sticky="e", padx=5)
        self.animal_species = ttk.Combobox(form, values=list(SPECIES), state="readonly", width=14)
        self.animal_species.grid(row=0, column=3, padx=5)
        self.animal_species.current(0)

        breed_label = ttk.Label(form, text="Breed:")
        breed_label.grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.animal_breed = ttk.Entry(form, width=22)
        self.animal_breed.grid(row=1, column=1, padx=5, pady=5)

        age_label = ttk.Label(form, text="Age (yrs):")
        age_label.grid(row=1, column=2, sticky="e", padx=5)
        self.animal_age = ttk.Entry(form, width=14)
        self.animal_age.grid(row=1, column=3, padx=5, sticky="w")

        add_button = ttk.Button(form, text="Add Animal", command=self.add_animal)
        add_button.grid(row=0, column=4, rowspan=2, padx=12)

        # Search bar
        search_frame = ttk.Frame(self.animals_tab)
        search_frame.pack(fill="x", padx=10)

        search_label = ttk.Label(search_frame, text="Search by name or species:")
        search_label.pack(side="left")

        self.animal_search = ttk.Entry(search_frame, width=28)
        self.animal_search.pack(side="left", padx=6)

        search_button = ttk.Button(search_frame, text="Search", command=self.refresh_animal_list)
        search_button.pack(side="left")

        clear_button = ttk.Button(search_frame, text="Clear", command=self.clear_search)
        clear_button.pack(side="left", padx=4)

        # List of animals
        list_frame = ttk.LabelFrame(self.animals_tab, text="Animals in the Shelter")
        list_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical")
        self.animal_listbox = tk.Listbox(list_frame, font=("Courier", 10), yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.animal_listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.animal_listbox.pack(fill="both", expand=True)

    def build_adopters_tab(self):
        form = ttk.LabelFrame(self.adopters_tab, text="Register a New Adopter")
        form.pack(fill="x", padx=10, pady=10)

        first_label = ttk.Label(form, text="First Name:")
        first_label.grid(row=0, column=0, sticky="e", padx=5, pady=5)
        self.adopter_first = ttk.Entry(form, width=22)
        self.adopter_first.grid(row=0, column=1, padx=5, pady=5)

        last_label = ttk.Label(form, text="Last Name:")
        last_label.grid(row=0, column=2, sticky="e", padx=5)
        self.adopter_last = ttk.Entry(form, width=22)
        self.adopter_last.grid(row=0, column=3, padx=5)

        phone_label = ttk.Label(form, text="Phone:")
        phone_label.grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.adopter_phone = ttk.Entry(form, width=22)
        self.adopter_phone.grid(row=1, column=1, padx=5, pady=5)

        email_label = ttk.Label(form, text="Email:")
        email_label.grid(row=1, column=2, sticky="e", padx=5)
        self.adopter_email = ttk.Entry(form, width=22)
        self.adopter_email.grid(row=1, column=3, padx=5)

        register_button = ttk.Button(form, text="Register Adopter", command=self.add_adopter)
        register_button.grid(row=0, column=4, rowspan=2, padx=12)

        list_frame = ttk.LabelFrame(self.adopters_tab, text="Registered Adopters")
        list_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical")
        self.adopter_listbox = tk.Listbox(list_frame, font=("Courier", 10), yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.adopter_listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.adopter_listbox.pack(fill="both", expand=True)

    def build_adoptions_tab(self):
        form = ttk.LabelFrame(self.adoptions_tab, text="Process an Adoption")
        form.pack(fill="x", padx=10, pady=10)

        animal_label = ttk.Label(form, text="Available Animal:")
        animal_label.grid(row=0, column=0, sticky="e", padx=5, pady=8)
        self.adoption_animal = ttk.Combobox(form, state="readonly", width=40)
        self.adoption_animal.grid(row=0, column=1, padx=5, pady=8)

        adopter_label = ttk.Label(form, text="Adopter:")
        adopter_label.grid(row=1, column=0, sticky="e", padx=5, pady=8)
        self.adoption_adopter = ttk.Combobox(form, state="readonly", width=40)
        self.adoption_adopter.grid(row=1, column=1, padx=5, pady=8)

        process_button = ttk.Button(form, text="Process Adoption", command=self.process_adoption)
        process_button.grid(row=0, column=2, rowspan=2, padx=15)

        self.stats_label = ttk.Label(self.adoptions_tab, text="", anchor="w")
        self.stats_label.pack(fill="x", padx=14)

        log_frame = ttk.LabelFrame(self.adoptions_tab, text="Completed Adoptions Log")
        log_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(log_frame, orient="vertical")
        self.adoption_log = tk.Text(log_frame, font=("Courier", 10), state="disabled", yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.adoption_log.yview)
        scrollbar.pack(side="right", fill="y")
        self.adoption_log.pack(fill="both", expand=True)

    
    def add_animal(self):
        """Read the animal form, check it, and add a new Animal."""
        name = self.animal_name.get().strip()
        species = self.animal_species.get()
        breed = self.animal_breed.get().strip()
        age = self.animal_age.get().strip()

        # Check that nothing was left blank.
        if name == "":
            messagebox.showerror("Missing Information", "Please enter the animal's name.")
            return
        if breed == "":
            messagebox.showerror("Missing Information", "Please enter the animal's breed.")
            return
        if age == "":
            messagebox.showerror("Missing Information", "Please enter the animal's age.")
            return

        # Check that the age is a number.
        if not age.isdigit():
            messagebox.showerror("Invalid Age", "Age must be a whole number, such as 3.")
            return

        age = int(age)
        if age > 30:
            messagebox.showerror("Invalid Age", "Age must be between 0 and 30 years.")
            return

        # The ID is one more than the number of animals already added.
        animal_id = len(self.animals) + 1

        new_animal = Animal(animal_id, name, species, breed, age)
        self.animals.append(new_animal)

        # Empty the form so the next animal can be typed in.
        self.animal_name.delete(0, "end")
        self.animal_breed.delete(0, "end")
        self.animal_age.delete(0, "end")
        self.animal_species.current(0)

        self.refresh_all()
        self.status.config(text=f"Added {name} (ID {animal_id}).")

    def add_adopter(self):
        """Read the adopter form, check it, and add a new Adopter."""
        first_name = self.adopter_first.get().strip()
        last_name = self.adopter_last.get().strip()
        phone = self.adopter_phone.get().strip()
        email = self.adopter_email.get().strip()

        if first_name == "":
            messagebox.showerror("Missing Information", "Please enter a first name.")
            return
        if last_name == "":
            messagebox.showerror("Missing Information", "Please enter a last name.")
            return
        if phone == "":
            messagebox.showerror("Missing Information", "Please enter a phone number.")
            return
        if email == "":
            messagebox.showerror("Missing Information", "Please enter an email address.")
            return

        # Count the digits in the phone number so that formats like
        # 219-555-0142 are still accepted.
        digit_count = 0
        for character in phone:
            if character.isdigit():
                digit_count = digit_count + 1

        if digit_count != 10:
            messagebox.showerror("Invalid Phone", "Phone number must have 10 digits.")
            return

        if "@" not in email:
            messagebox.showerror("Invalid Email", "Please enter a valid email address.")
            return

        adopter_id = len(self.adopters) + 1

        new_adopter = Adopter(adopter_id, first_name, last_name, phone, email)
        self.adopters.append(new_adopter)

        self.adopter_first.delete(0, "end")
        self.adopter_last.delete(0, "end")
        self.adopter_phone.delete(0, "end")
        self.adopter_email.delete(0, "end")

        self.refresh_all()
        self.status.config(text=f"Registered {new_adopter.get_full_name()} (ID {adopter_id}).")

    def process_adoption(self):
        """Link the chosen animal and adopter and save the adoption."""
        available = self.get_available_animals()

        if len(available) == 0:
            messagebox.showerror("No Animals", "There are no animals available for adoption.")
            return
        if len(self.adopters) == 0:
            messagebox.showerror("No Adopters", "Please register an adopter first.")
            return

        animal_choice = self.adoption_animal.get()
        adopter_choice = self.adoption_adopter.get()

        if animal_choice == "" or adopter_choice == "":
            messagebox.showerror("Nothing Selected", "Please choose both an animal and an adopter.")
            return

        # Look up the objects using the dictionaries.
        animal = self.animal_choices[animal_choice]
        adopter = self.adopter_choices[adopter_choice]

        record_id = len(self.adoption_records) + 1
        today = str(date.today())

        # Create the record, then update the animal and the adopter.
        new_record = AdoptionRecord(record_id, animal, adopter, today)
        self.adoption_records.append(new_record)
        animal.mark_adopted()
        adopter.add_pet(animal.animal_id)

        self.refresh_all()
        self.status.config(text=new_record.get_summary())
        messagebox.showinfo("Adoption Complete", f"{animal.name} is going home with {adopter.get_full_name()}!")

    def clear_search(self):
        """Empty the search box and show all animals again."""
        self.animal_search.delete(0, "end")
        self.refresh_animal_list()

    # -----------------------------------------------------------------
    # Helper methods
    # -----------------------------------------------------------------
    def get_available_animals(self):
        """Return a list of the animals that have not been adopted."""
        available = []
        for animal in self.animals:
            if animal.is_available:
                available.append(animal)
        return available

    def search_animals(self, keyword):
        """Return the animals whose name or species matches the keyword."""
        keyword = keyword.strip().lower()

        if keyword == "":
            return self.animals

        matches = []
        for animal in self.animals:
            if keyword in animal.name.lower() or keyword in animal.species.lower():
                matches.append(animal)
        return matches

    def get_statistics(self):
        """Count the animals and work out the average age."""
        available = self.get_available_animals()

        # ARRAY: holds the ages as a block of integers. The "i" means
        # every value in the array must be an integer.
        ages = array("i")
        for animal in available:
            ages.append(animal.age)

        if len(ages) > 0:
            average_age = round(sum(ages) / len(ages), 1)
        else:
            average_age = 0.0

        # DICTIONARY: counts how many of each species are available.
        species_counts = {}
        for animal in available:
            if animal.species in species_counts:
                species_counts[animal.species] = species_counts[animal.species] + 1
            else:
                species_counts[animal.species] = 1

        stats = {
            "total_animals": len(self.animals),
            "available": len(available),
            "adopted": len(self.animals) - len(available),
            "adopters": len(self.adopters),
            "adoptions": len(self.adoption_records),
            "average_age": average_age,
            "species_counts": species_counts,
        }
        return stats

    # -----------------------------------------------------------------
    # Updating the screen
    # -----------------------------------------------------------------
    def refresh_all(self):
        self.refresh_animal_list()
        self.refresh_adopter_list()
        self.refresh_dropdowns()
        self.refresh_log()
        self.refresh_stats()

    def refresh_animal_list(self):
        self.animal_listbox.delete(0, "end")
        keyword = self.animal_search.get()
        matches = self.search_animals(keyword)

        if len(matches) == 0:
            self.animal_listbox.insert("end", "  (no animals to show)")
            return

        for animal in matches:
            self.animal_listbox.insert("end", "  " + animal.get_summary())

    def refresh_adopter_list(self):
        self.adopter_listbox.delete(0, "end")

        if len(self.adopters) == 0:
            self.adopter_listbox.insert("end", "  (no adopters registered yet)")
            return

        for adopter in self.adopters:
            self.adopter_listbox.insert("end", "  " + adopter.get_summary())

    def refresh_dropdowns(self):
        """Rebuild the two dropdown menus on the Adoptions tab."""
        self.animal_choices = {}
        animal_labels = []
        for animal in self.get_available_animals():
            label = f"#{animal.animal_id} {animal.name} ({animal.species})"
            self.animal_choices[label] = animal
            animal_labels.append(label)

        self.adopter_choices = {}
        adopter_labels = []
        for adopter in self.adopters:
            label = f"#{adopter.adopter_id} {adopter.get_full_name()}"
            self.adopter_choices[label] = adopter
            adopter_labels.append(label)

        self.adoption_animal["values"] = animal_labels
        self.adoption_adopter["values"] = adopter_labels
        self.adoption_animal.set("")
        self.adoption_adopter.set("")

    def refresh_log(self):
        self.adoption_log.config(state="normal")
        self.adoption_log.delete("1.0", "end")

        if len(self.adoption_records) == 0:
            self.adoption_log.insert("end", "No adoptions have been processed yet.\n")
        else:
            for record in self.adoption_records:
                self.adoption_log.insert("end", record.get_summary() + "\n")

        self.adoption_log.config(state="disabled")

    def refresh_stats(self):
        stats = self.get_statistics()

        # Build the species breakdown text, for example "Dog: 1, Cat: 2".
        breakdown = ""
        for species in stats["species_counts"]:
            count = stats["species_counts"][species]
            if breakdown != "":
                breakdown = breakdown + ", "
            breakdown = breakdown + species + ": " + str(count)

        text = f"Available: {stats['available']}  |  Adopted: {stats['adopted']}  |  Adopters: {stats['adopters']}  |  Avg age: {stats['average_age']} yrs"
        if breakdown != "":
            text = text + "  |  " + breakdown

        self.stats_label.config(text=text)

    # -----------------------------------------------------------------
    # Sample data
    # -----------------------------------------------------------------
    def load_sample_data(self):
        """Add a few animals and adopters so the app is not empty."""
        # A LIST of TUPLES. Each tuple holds one row of starting data.
        starter_animals = [
            ("Max", "Dog", "Labrador Retriever", 3),
            ("Luna", "Cat", "Tabby", 2),
            ("Buddy", "Dog", "Beagle", 5),
            ("Clover", "Rabbit", "Holland Lop", 1),
            ("Kiwi", "Bird", "Parakeet", 4),
        ]

        starter_adopters = [
            ("Maria", "Alvarez", "219-555-0142", "maria.alvarez@example.com"),
            ("James", "Whitfield", "219-555-0177", "jwhitfield@example.com"),
        ]

        for starter in starter_animals:
            animal_id = len(self.animals) + 1
            new_animal = Animal(animal_id, starter[0], starter[1], starter[2], starter[3])
            self.animals.append(new_animal)

        for starter in starter_adopters:
            adopter_id = len(self.adopters) + 1
            new_adopter = Adopter(adopter_id, starter[0], starter[1], starter[2], starter[3])
            self.adopters.append(new_adopter)
