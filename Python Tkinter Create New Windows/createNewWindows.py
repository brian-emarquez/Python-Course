# Python Tkinter Create New Window
# Python Tkinter Crear nueva ventana

from pathlib import Path
from tkinter import *
from PIL import ImageTk, Image

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Create New Windows")
root.iconbitmap(BASE_DIR / "icon.ico")


def open():
    global my_img

    top = Toplevel()  # abre 2 ventanas
    top.title("My Second Windows")
    top.iconbitmap(BASE_DIR / "icon.ico")
    my_img = ImageTk.PhotoImage(Image.open(BASE_DIR / "image.jpg"))
    my_label = Label(top, image=my_img).pack()
    btn2 = Button(top, text="Close Window", command=top.destroy).pack()


btn = Button(root, text="Open Second windos", command=open).pack()


root.mainloop()
