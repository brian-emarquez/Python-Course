# Python Tkinter Using Databases

from pathlib import Path
from tkinter import *
import sqlite3

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Learn to Tkinter")
root.iconbitmap(BASE_DIR / "db.ico")
root.geometry("400x400")

# Databases
# Create a database or connect to one
conn = sqlite3.connect(BASE_DIR / "address_book.db")

# create cursor
c = conn.cursor()

# Create Tables
c.execute("""CREATE TABLE IF NOT EXISTS adreesses (
            first_name text, 
            last_name text,
            address text,
            city text,
            zipcode integer
            )""")

# Commit changes
conn.commit()

# Close connection
conn.close()

root.mainloop()
