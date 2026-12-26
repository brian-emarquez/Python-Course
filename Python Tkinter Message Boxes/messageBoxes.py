# Pyhton Tkinter Message Boxes

from pathlib import Path
from tkinter import *
from tkinter import messagebox

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Learn to Python")
root.iconbitmap(BASE_DIR / "icon.ico")

# =====Tabla======#
# showinfo       #
# showwarning    #
# showerror      #
# askquestion    #
# askokcancel    #
# askyesno       #
# ================#


def popup():
    response = messagebox.askokcancel("this is my Popup!", "Hello world")  #
    Label(root, text=response).pack()

    if response == 1:
        Label(root, text="You clicked yes!").pack()
    else:
        Label(root, text="You clicked No!").pack()


Button(root, text="Popup", command=popup).pack()
root.mainloop()
