# Python Tkinter MariaDB

import os
from pathlib import Path
from tkinter import *

# import mysql.connector
import mysql.connector as mariadb


BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter MariaDB")
root.iconbitmap(BASE_DIR / "check.ico")
root.geometry("400x200")

# mydb = mysql.connector.connect(
conn = mariadb.connect(
    host="127.0.0.1", port=3307, user="briandb", password=os.getenv("DB_PASSWORD", "")
)

print(conn)
conn.close()
root.mainloop()
