# CRUD

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent

miConexion = sqlite3.connect(BASE_DIR / "GestionProductos")
miCursor = miConexion.cursor()

# READ - LECTURA
# miCursor.execute("SELECT * from PRODUCTOS WHERE SECCION='Confeccion'")

# productos=miCursor.fetchall()
# print(productos)


# Update - ACTUALIZACION
# miCursor.execute("UPDATE PRODUCTOS SET PRECIO='40' WHERE  NOMBRE_ARTICULO='Peleta'")

# DELETE
miCursor.execute("DELETE FROM PRODUCTOS WHERE ID=4")


miConexion.commit()
miConexion.close()
