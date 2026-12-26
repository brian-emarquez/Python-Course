# BBDDD III
#


from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent

miConexion = sqlite3.connect(BASE_DIR / "GestionProductos")
miCursor = miConexion.cursor()

miCursor.execute("""
    CREATE TABLE IF NOT EXISTS PRODUCTOS (
    CODIGO_ARTICULO VARCHAR(4) PRIMARY KEY,
    NOMBRE_ARTICULO VARCHAR(50),
    PRECIO INTEGER,
    SECCION VARCHAR(20))
""")

productos = [
    ("AR01", "Peleta", 20, "Jugueteria"),
    ("AR02", "Pantalon", 15, "Confeccion"),
    ("AR03", "Destornillador", 25, "Ferreteria"),
    ("AR04", "Jarron", 45, "Ceramica"),
]

miCursor.executemany("INSERT OR IGNORE INTO PRODUCTOS VALUES (?,?,?,?)", productos)


miConexion.commit()
miConexion.close()
