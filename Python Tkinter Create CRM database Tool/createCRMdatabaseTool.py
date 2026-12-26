# Python Tkinter Create CRM database Tool
#

import os
from pathlib import Path
from tkinter import *
import mysql.connector

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Create CRM database Tool")
root.iconbitmap(BASE_DIR / "check.ico")
root.geometry("400x200")

mydb = mysql.connector.connect(
    host="127.0.0.1", port=3308, user="briandb", password=os.getenv("DB_PASSWORD", "")
)

print(mydb)
root.mainloop()
