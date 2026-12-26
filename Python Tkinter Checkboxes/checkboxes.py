# Python Tkinter Checkboxes
# Casillas de verificación de Python Tkinter

from pathlib import Path
from tkinter import *

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Learn to Checkboxes")
root.iconbitmap(BASE_DIR / "icon.ico")
root.geometry("400x400")


# Funciones
def show():
    myLabel = Label(root, text=var.get()).pack()


var = StringVar()
c = Checkbutton(
    root, text="Check this box. I dare you!", variable=var, onvalue="On", offvalue="Off"
)
c.deselect()  # Seleccion del del checkBoxs
c.pack()

myLabel = Label(root, text=var.get()).pack()
myButton = Button(root, text="Show selection", command=show).pack()

root.mainloop()
