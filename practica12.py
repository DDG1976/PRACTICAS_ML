import cv2
import numpy as np

capturar_video = cv2.VideoCapture(0) # 0 para la cámara predeterminada, o puedes usar el índice de la cámara si tienes varias
while (capturar_video.isOpened()): # verificamos que la cámara se haya abierto correctamente
    ret, frame = capturar_video.read() # leemos un frame de la cámara, ret es un booleano que indica si se leyó correctamente, frame es la imagen capturada
    if ret == True: # si se leyó correctamente el frame, continuamos con el procesamiento
        frame = cv2.flip(frame, 1) 
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV) 
        #azul_alto = np.array([140, 255, 255])
        #rojo_bajo1 = np.array([0, 100, 20])
        #rojo_alto1 = np.array([5, 255, 255])
        #cafe_bajo = np.array([10, 100, 20])
        #cafe_alto = np.array([20, 255, 255])
        negro_bajo = np.array([0, 0, 0]) 
        negro_alto = np.array([179, 255, 50])
        kernel = np.ones((7, 7), np.uint8)
        mascara = cv2.inRange(hsv, negro_bajo, negro_alto)
        mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel)
        mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)
        resultado = cv2.bitwise_and(frame, frame, mask=mascara)
        resultado[mascara > 0] = (10, 155, 25)   # verde en las zonas marrones
        cv2.namedWindow('Video Original',cv2.WINDOW_NORMAL)
        cv2.namedWindow('Video en vivo', cv2.WINDOW_NORMAL)
        cv2.imshow('Video Original', frame)
        cv2.imshow('Video en vivo', resultado) 
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break
capturar_video.release()
cv2.destroyAllWindows()