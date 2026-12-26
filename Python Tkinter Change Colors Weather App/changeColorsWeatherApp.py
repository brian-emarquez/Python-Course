# Python Tkinter Change Colors Weather App
# Python Tkinter Cambiar colores Aplicación del tiempo


import os
from pathlib import Path
from tkinter import *
import requests
import json

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Python Tkinter Build a Weather App")
root.iconbitmap(BASE_DIR.parent / "Python Tkinter Build a Weather App/weather.ico")
root.geometry("450x50")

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
    category = api[0]["Category"]["Name"]

    if category == "Good":
        weather_color = "#0C0"
    elif category == "Moderate":
        weather_color = "#FFFF00"
    elif category == "Unhealthy for Sensitive Groups":
        weather_color = "#ff9900"
    elif category == "Unhealthy":
        weather_color = "#FF0000"
    elif category == "Very Unhealthy":
        weather_color = "#990066"
    elif category == "Hazardous":
        weather_color = "#660000"

    root.configure(background=weather_color)

    myLabel = Label(
        root,
        text=city + " Air Quality " + str(qualty) + " " + category,
        font=("Helvetica", 20),
        background=weather_color,
    )
    myLabel.pack()

except Exception as e:
    Label(root, text=f"Error: {type(e).__name__}").pack()


root.mainloop()
