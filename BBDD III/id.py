# BBDDD III
#

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent

miConexion = sqlite3.connect(BASE_DIR / "GestionProductos_id")
miCursor = miConexion.cursor()

miCursor.execute("""
    CREATE TABLE IF NOT EXISTS PRODUCTOS (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    NOMBRE_ARTICULO VARCHAR(50),
    PRECIO INTEGER,
    SECCION VARCHAR(20))
""")

productos = [
    ("Peleta", 20, "Jugueteria"),
    ("Pantalon", 15, "Confeccion"),
    ("Destornillador", 25, "Ferreteria"),
    ("Jarron", 45, "Ceramica"),
]

miCursor.executemany("INSERT INTO PRODUCTOS VALUES (NULL,?,?,?)", productos)


miConexion.commit()
miConexion.close()
