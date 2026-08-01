import tkinter as tk

from app import ShelterApp


def main():
    root = tk.Tk()
    app = ShelterApp(root, load_samples=True)
    root.mainloop()


main()
