import numpy as np
import cv2
import imutils
from datetime import datetime

camara = cv2.VideoCapture("video1.mp4")
camara.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camara.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
fpd = camara.get(cv2.CAP_PROP_FPS)
tiempo = int(700 / fpd)   # esto lo mantengo como lo tenías

while(True):
    ret, frame = camara.read()
    if ret == False:
        break
    
    # quitamos el datetime.now().second que rompía todo
    frame = imutils.resize(frame, width=640)
    framegris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    cafe_bajo = np.array([10, 100, 20])
    cafe_alto = np.array([20, 255, 255])
    
    kernel = np.ones((7, 7), np.uint8)
    mascara = cv2.inRange(hsv, cafe_bajo, cafe_alto)
    mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel)
    mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)
    
    resultado = cv2.bitwise_and(frame, frame, mask=mascara)
    resultado[mascara > 0] = (10, 155, 25)   # verde en las zonas marrones
    
    framegris = cv2.cvtColor(framegris, cv2.COLOR_GRAY2BGR)  # corregido: usamos framegris
    framegris = cv2.add(framegris, resultado)
    frame = cv2.add(frame, resultado)
    
    cv2.namedWindow("Video Original", cv2.WINDOW_NORMAL)
    cv2.imshow("Video Original", frame)
    cv2.imshow("Video con mascara", resultado)
    cv2.imshow("Video en escala de grises", framegris)
    
    # ← Solo UN waitKey, usando la variable tiempo que ya tenías
    tecla = cv2.waitKey(tiempo) & 0xFF
    # Si se presiona 'g', guardamos la imagen con un nombre único basado en la hora actual
    if tecla == ord('g'):
        # cambiamos solo el nombre para que no se sobreescriba siempre el mismo archivo
        nombre = "archivo_" + str(datetime.now().strftime("%H%M%S")) + ".jpg"
        cv2.imwrite(nombre, framegris)
    
    if tecla == ord('q'):
        break

camara.release()
cv2.destroyAllWindows()