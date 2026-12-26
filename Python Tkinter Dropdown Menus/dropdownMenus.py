# Python Tkinter Dropdown Menus
# Menús desplegables de Python Tkinter


from pathlib import Path
from tkinter import *

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Learn to Tkinter")
root.iconbitmap(BASE_DIR / "icon.ico")
root.geometry("400x400")


# Drop down Boxes
def show():
    myLabel = Label(root, text=clicked.get()).pack()


options = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

clicked = StringVar()
clicked.set("Dias de la Semana")  # options[0]

drop = OptionMenu(root, clicked, *options)
drop.pack()

myButton = Button(root, text="Show Selection", command=show).pack()

root.mainloop()
