# Python Tkinter How To add Excel Spreadsheet columns to listbox
# Python Tkinter Cómo agregar columnas de hoja de cálculo de Excel al cuadro de lista

from pathlib import Path
from tkinter import *
from openpyxl import load_workbook

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter How To add Excel Spreadsheet columns to listbox")
root.iconbitmap(BASE_DIR / "icons/excel.ico")
root.geometry("500x500")

# my_list =["one", "two", "three"]


# select function
def select(e):
    my_label.config(text=my_listbox.get(ANCHOR))


# Create ListBox
my_listbox = Listbox(root, width=45)
my_listbox.pack(pady=20)

# for item in my_list:
#    my_listbox.insert(END, item)

# Create a wb
wb = load_workbook(BASE_DIR / "documents/name_color.xlsx")
# set active worksheet
ws = wb.active

# Grab a column of data
col_a = ws["A"]
col_b = ws["B"]

for item in col_a:
    my_listbox.insert(END, item.value)

my_label = Label(root, text="Select Item...", font=("Helvetica", 18))
my_label.pack(pady=20)

# Create listbox binding
my_listbox.bind("<ButtonRelease-1>", select)

root.mainloop()
