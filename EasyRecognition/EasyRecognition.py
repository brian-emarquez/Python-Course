"""Reconocimiento Facial"""

import cv2
import os
from pathlib import Path
from mtcnn.mtcnn import MTCNN


direccion = str(Path(__file__).resolve().parent / "images")
nombre = "brian sin tapabocas"
carpeta = direccion + "/" + nombre


if not os.path.exists(carpeta):
    os.makedirs(carpeta)
    print("carpeta creada: ", carpeta)

detector = MTCNN()
cap = cv2.VideoCapture(0)
Count = 0

while True:
    ret, frame = cap.read()
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    copia = frame.copy()

    caras = detector.detect_faces(copia)

    for i in range(len(caras)):
        x1, y1, ancho, alto = caras[i]["box"]
        x2, y2 = x1 + ancho, y1 + alto
        cara_reg = frame[y1:y2, x1:x2]
        cara_reg = cv2.resize(cara_reg, (150, 200), interpolation=cv2.INTER_AREA)

        cv2.imwrite(carpeta + "/rostro_{}.jpg".format(Count), cara_reg)
        Count += 1

    cv2.imshow("Entrenamiento", frame)

    t = cv2.waitKey(1)
    if t == 27 or Count >= 300:
        break

cap.release()
cv2.destroyAllWindows()
