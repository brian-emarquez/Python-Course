from pathlib import Path
import pickle

fichero = open(Path(__file__).with_name("Lista_nombres"), "rb")  # leemos el archivo binario

lista = pickle.load(fichero)  # Metodo Leoad para Leer y lo asgnamos a lista
print(lista)
