#  Python Tkinter Using Other Python Programs in you App
#  Python Tkinter usando otros programas de Python en su aplicación

from pathlib import Path
from tkinter import *
from namer import nameit

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Using Other Python Programs in you App")
root.iconbitmap(BASE_DIR / "icons/h.ico")
root.geometry("500x350")


def submit():
    greet = nameit(my_box.get())
    my_label.config(text=greet)


my_box = Entry(root)
my_box.pack(pady=20)

my_label = Label(root, text="", font=("Helvetica", 18))
my_label.pack(pady=20)

my_button = Button(root, text="Submit Name", command=submit)
my_button.pack(pady=20)


root.mainloop()
