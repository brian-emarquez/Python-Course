import pywhatkit as kit
import schedule
import time
import os

# Número en formato internacional, por ejemplo +51XXXXXXXXX
NUMERO_DESTINO = os.environ["WHATSAPP_NUMERO"]


def send_whatsapp_message():
    # Número de teléfono en formato internacional
    kit.sendwhatmsg(NUMERO_DESTINO, "Hola, este es un mensaje programado", 14, 0)


# Programar el envío para las 14:00 (2:00 PM)
schedule.every().day.at("13:58").do(send_whatsapp_message)

while True:
    # Revisa cada segundo si hay alguna tarea programada
    schedule.run_pending()
    time.sleep(1)
