from pathlib import Path
from date import date
import os

BASE_DIR = Path(__file__).resolve().parent


date1 = date()
init = f"{BASE_DIR}/file/"

# Ruta del archivo de texto
# ruta_archivo = 'rename\\Reporte de cobros-CREP-CUOTA-03_08_2024 (1).txt'
# Reporte de cobros-CREP-AHORRO-03_08_2024

ruta_archivo_cuota = f"{init}Reporte de cobros-CREP-CUOTA-{date1} (1).txt"
ruta_archivo_ahorro = f"{init}Reporte de cobros-CREP-AHORRO-{date1}.txt"

# Nuevo nombre del archivo
nuevo_nombre_cuota = "CREP7390.txt"
nuevo_nombre_ahorro = "CREP7391.txt"

renombrados = {
    ruta_archivo_cuota: nuevo_nombre_cuota,
    ruta_archivo_ahorro: nuevo_nombre_ahorro,
}

for ruta, nuevo_nombre in renombrados.items():
    if not os.path.exists(ruta):
        print(f"El archivo no existe: {ruta}")
        continue

    nueva_ruta = os.path.join(os.path.dirname(ruta), nuevo_nombre)
    try:
        os.rename(ruta, nueva_ruta)
        print(f"Archivo renombrado con éxito a: {nueva_ruta}")
    except OSError as e:
        print(f"Ocurrió un error al renombrar el archivo: {e}")
