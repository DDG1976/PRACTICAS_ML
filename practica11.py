import cv2
import numpy as np
from moviepy import VideoFileClip
import pygame

videoReal = "video.mp4"

# ─── Cargar audio con moviepy y reproducirlo con pygame ──────────────────────
videoR = VideoFileClip(videoReal)
audioReal = videoR.audio

pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)

if audioReal is not None:
    audioReal.write_audiofile("temp_audio.wav", codec='pcm_s16le')
    pygame.mixer.music.load("temp_audio.wav")
    pygame.mixer.music.play()

# ─── Video con OpenCV ────────────────────────────────────────────────────────
video = cv2.VideoCapture(videoReal)
fps = video.get(cv2.CAP_PROP_FPS)
if fps <= 0:
    fps = 30
tiempo = int(1000 / fps)

while True:
    f, frame = video.read()
    if f == True:
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        rojo1 = np.array([0, 100, 20])
        rojo2 = np.array([5, 255, 255])
        rojo3 = np.array([175, 100, 20])
        rojo4 = np.array([179, 255, 255])
        
        kernel = np.ones((7, 7), np.uint8)
        
        mascara1 = cv2.inRange(hsv, rojo1, rojo2)
        mascara2 = cv2.inRange(hsv, rojo3, rojo4)
        mascara = cv2.add(mascara1, mascara2)
        
        mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel)
        mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel)
        
        resultado = cv2.bitwise_and(frame, frame, mask=mascara)
        resultado[mascara > 0] = (10, 155, 25)   # verde en las zonas rojas
        
        cv2.namedWindow("NuevoFrame", cv2.WINDOW_NORMAL)
        cv2.imshow("NuevoFrame", resultado)
        
        cv2.namedWindow("Frame", cv2.WINDOW_NORMAL)
        cv2.imshow("Frame", frame)
        
        if cv2.waitKey(tiempo) & 0xFF == ord('a'):
            break
    else:
        break

video.release()
cv2.destroyAllWindows()

# Opcional: para que no quede el archivo temporal (puedes quitarlo si quieres)
pygame.mixer.music.stop()
pygame.mixer.quit()
# import os
# if os.path.exists("temp_audio.wav"):
#     os.remove("temp_audio.wav")