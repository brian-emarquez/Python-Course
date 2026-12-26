# Recuperar Objetos

from pathlib import Path
import pickle

# pickle necesita la clase importada para reconstruir los objetos
from SerializacionII import Vehiculos  # noqa: F401

ficheroApertura = open(Path(__file__).with_name("LosCoches"), "rb")

misCoches = pickle.load(ficheroApertura)

ficheroApertura.close()

for i in misCoches:
    print(i.estado())
