# Archivos EXternos

# Ojeticos : Persistencia de datos
# Mejos de Archivos externos
# Trabajo de BBDD

from pathlib import Path
from io import open

# creamos un txt, APERTURA
archivo_texto = open(
    Path(__file__).with_name("archivo.txt"), "w"
)  # W : para abir el modo escritura
frase = "Estupendo dia  estudiar python \n El dia de hoy"

# MANUPULACION
archivo_texto.write(frase)

# CIERRE

archivo_texto.close()
