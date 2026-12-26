# Recuperar Objetos

from pathlib import Path
import pickle
from SerializacionII import Vehiculos

ficheroApertura = open(Path(__file__).with_name("LosCoches"),"rb")

misCoches = pickle.load(ficheroApertura)

ficheroApertura.close()

for i in misCoches:
    print(i.estado())
