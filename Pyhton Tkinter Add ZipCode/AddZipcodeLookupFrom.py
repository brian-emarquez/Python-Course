# Pyhton Tkinter Add ZipCode

import os
from pathlib import Path
from tkinter import *
import requests
import json

BASE_DIR = Path(__file__).resolve().parent

root = Tk()
root.title("Pyhton Tkinter Add ZipCode")
root.iconbitmap(BASE_DIR / "weather.ico")
root.geometry("700x100")


# create zipcode lookup Function


def zipLookup():
    # zip.get()
    # zipLabel = Label(root, text=zip.get())
    # zipLabel.grid(row=1, column=0, columnspan=2)

    try:
        api_request = requests.get(
            "https://www.airnowapi.org/aq/observation/zipCode/current/",
            params={
                "format": "application/json",
                "zipCode": zip.get(),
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
        myLabel.grid(row=1, column=1, columnspan=2)

    except Exception as e:
        error_label = Label(root, text=f"Error: {type(e).__name__}")
        error_label.grid(row=1, column=1, columnspan=2)


# Consigue tu clave gratuita en https://docs.airnowapi.org/ y guárdala en la
# variable de entorno AIRNOW_API_KEY


# codigo postal
zip = Entry(root)
zip.grid(row=0, column=0, stick=W + E + N + S)

zipButton = Button(root, text="Lookup Zipcode", command=zipLookup)
zipButton.grid(row=0, column=1, stick=W + E + N + S)

root.mainloop()
