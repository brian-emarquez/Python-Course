#  Python Tkinter Ballon Text Tools
#  Herramientas de texto de globo de Python Tkinter

from pathlib import Path
from tkinter import *

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Ballon Text Tools")
root.iconbitmap(BASE_DIR / "icons/balloons.ico")
root.geometry("500x350")


# tkinter.tix se eliminó en Python 3.13, así que el globo se crea con un Toplevel
class Balloon:
    def __init__(self):
        self.window = None

    def bind_widget(self, widget, balloonmsg):
        widget.bind("<Enter>", lambda e: self.show(widget, balloonmsg))
        widget.bind("<Leave>", lambda e: self.hide())

    def show(self, widget, text):
        self.hide()
        self.window = Toplevel(widget)
        self.window.overrideredirect(True)
        x = widget.winfo_rootx() + 20
        y = widget.winfo_rooty() + widget.winfo_height() + 5
        self.window.geometry(f"+{x}+{y}")
        Label(self.window, text=text, bg="red", fg="white", bd=10).pack()

    def hide(self):
        if self.window:
            self.window.destroy()
            self.window = None


# Create Tolltio
tip = Balloon()

# Button
my_button = Button(root, text="Click me!")
my_button.pack(pady=50)

# Label
my_label = Label(root, text="Some Text", font=("Helvetica", 20))
my_label.pack(pady=20)

# Label
my_label = Label(root)
# Bind tooltip to Button
tip.bind_widget(my_button, balloonmsg="This is my awersome toolstip!")

# Bind tooltip to Button
tip.bind_widget(my_label, balloonmsg="This is my awersome toolstip!")


root.mainloop()
