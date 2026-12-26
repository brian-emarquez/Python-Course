from pathlib import Path
from tkinter import *

BASE_DIR = Path(__file__).resolve().parent

raiz=Tk()

raiz.title("Ventana de Prueba")
raiz.resizable(0,0) #ancho y alto 
raiz.iconbitmap(BASE_DIR.parent / "Iconos/system.ico")
raiz.geometry("750x550")#Tamaño de la venta
raiz.config(bg="white")

raiz.mainloop() #Bucle Infinito
