# Python Tkinter Update a Record II
# Python Tkinter Actualizar un registro II
# API
# Extraccion y manejo de datos

import os
from pathlib import Path
from tkinter import *
import requests
import json

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Build a Weather App")
root.iconbitmap(BASE_DIR / "weather.ico")
root.geometry("400x50")
root.configure(background="green")

# Consigue tu clave gratuita en https://docs.airnowapi.org/ y guárdala en la
# variable de entorno AIRNOW_API_KEY

try:
    api_request = requests.get(
        "https://www.airnowapi.org/aq/observation/zipCode/current/",
        params={
            "format": "application/json",
            "zipCode": "89129",
            "distance": 5,
            "API_KEY": os.getenv("AIRNOW_API_KEY", ""),
        },
        timeout=10,
    )
    api_request.raise_for_status()
    api = json.loads(api_request.content)
    city = api[0]["ReportingArea"]
    qualty = api[0]["AQI"]
    Category = api[0]["Category"]["Name"]
    texto = city + " Air Quality " + str(qualty) + " " + Category

except Exception as e:
    texto = f"Error: {type(e).__name__}"

myLabel = Label(root, text=texto, font=("Helvetica", 20), background="green")
myLabel.pack()


root.mainloop()
