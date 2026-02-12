import cv2
import numpy as np

capturar_video = cv2.VideoCapture(0)
while True:
    ret,frame = capturar_video.read()
    cv2.imshow('Visor',frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
capturar_video.release
cv2.destroyAllWindows()