# Python Tkinter Matplolib Charts
# numpy

from pathlib import Path
from tkinter import *
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Matplolib Charts")
root.iconbitmap(BASE_DIR / "check.ico")
root.geometry("400x200")


def graph():
    house_prices = np.random.normal(200000, 25000, 5000)
    # plt.pie(house_prices, 200) # tipo de grafico, granularidad
    # plt.pie(house_prices)
    plt.polar(house_prices)
    plt.show()


my_button = Button(root, text="Graph It!", command=graph)
my_button.pack()


root.mainloop()
