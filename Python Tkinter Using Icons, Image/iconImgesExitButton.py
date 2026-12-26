# Python Tkinter Using Icons, Images And Exit Buttons
# pillow


from pathlib import Path
from tkinter import *
from PIL import ImageTk, Image

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Learn To Code at Code")  # titulo
root.iconbitmap(BASE_DIR / "icon.ico")


my_img = ImageTk.PhotoImage(Image.open(BASE_DIR / "django.gif"))
my_label = Label(image=my_img)
my_label.pack()


# close
button_quit = Button(root, text="Exit Program", command=root.quit)
button_quit.pack()

root.mainloop()
