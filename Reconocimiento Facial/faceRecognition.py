############################################
# face Recognition
# Detencion de Rostros
############################################

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent

PersonalName = "Brian"
dataPath = str(BASE_DIR / "data")
personPath = dataPath + "/" + PersonalName

if not os.path.exists(personPath):
    print("Carperta creda", personPath)
    os.makedirs(personPath)
