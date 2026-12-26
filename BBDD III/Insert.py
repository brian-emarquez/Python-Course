# Insert
from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent

miConexion = sqlite3.connect(BASE_DIR / "GestionProductos")
miCursor = miConexion.cursor()

miCursor.execute("INSERT OR IGNORE INTO PRODUCTOS VALUES ('AR05', 'Tran', 15, 'jugueteria')")

miConexion.commit()
miConexion.close()
