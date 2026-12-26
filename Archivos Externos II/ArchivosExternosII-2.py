# Archivos Externos II - 2

from pathlib import Path
from io import open

# creamos un txt, APERTURA
archivo_texto = open(Path(__file__).with_name("archivo.txt"), "r")  # r : modo lectura

#
archivo_texto.seek(len(archivo_texto.readline()))
print(archivo_texto.read())
