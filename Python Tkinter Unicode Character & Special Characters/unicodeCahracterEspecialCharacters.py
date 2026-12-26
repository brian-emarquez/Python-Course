# Python Tkinter Unicode Character & Special Characters
# Caracteres especiales y caracteres Unicode de Python Tkinter

from pathlib import Path
from tkinter import *

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Unicode Character & Special Characters!")
root.iconbitmap(BASE_DIR / "avatar.ico")
root.geometry("400x400")

my_label = Label(root, text="41" + "\u00b0", font=("Helvetica", 32)).pack(pady=10)
my_button = Button(root, text="\u00ab", font=("Helvetica", 32)).pack(pady=10)
my_button1 = Button(root, text="\u00bb", font=("Helvetica", 32)).pack(pady=10)


root.mainloop()
