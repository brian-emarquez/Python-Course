# Interfas Grafica III
# Label

from pathlib import Path
from tkinter import *

BASE_DIR = Path(__file__).resolve().parent
root = Tk()

miFrame = Frame(root, width=500, height=400)
miFrame.pack()
miImagen = PhotoImage(file=BASE_DIR / "giphy.gif")

# Label
miLabel = Label(miFrame, text="Hola Mundo", fg="red", font=("Comic Sans MS", 18))
miLabel.place(x=190, y=10)

Label(miFrame, image=miImagen).place(x=50, y=50)

root.mainloop()  # Bucle Infinito
