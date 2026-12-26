# Python Tkinter Build a Geography Flashcard APP
# Python Tkinter crea una aplicación de tarjeta de geografía

from pathlib import Path
from tkinter import *

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Build a Geography Flashcard APP!")
root.iconbitmap(BASE_DIR / "avatar.ico")
root.geometry("400x400")

root.mainloop()
