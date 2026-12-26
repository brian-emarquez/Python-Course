# BBDD I
# Coneccion con base de datos
# SGDB
# Sql server, Oracle, Mysql, SQLITE, PostSQL, etc

# Module Imports
# import mariadb
# import sys

from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent

miConexion = sqlite3.connect(BASE_DIR / "PrimeraBase")
miCursor = miConexion.cursor()

# miCursor.execute("CREATE TABLE PRODUCTOS (NOMBRE_ARTICULO VARCHAR(50), PRECIO INTEGER, SECCION VARCHAR(20))")
miCursor.execute("INSERT INTO PRODUCTOS VALUES('BALON',15,'DEPORTES')")
miConexion.commit()

miConexion.close()
