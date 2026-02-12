import cv2
import easygui as ventana
from tkinter import messagebox

imagen = cv2.imread("descarga.jpeg")
copia = imagen.copy()

imagen2 = cv2.cvtColor(copia,cv2.COLOR_BGR2HSV)
H,S,V=cv2.split(imagen2)
R,G,B = cv2.split(imagen)

cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen",imagen)

cv2.namedWindow("R",cv2.WINDOW_NORMAL)
cv2.imshow("R",R)
cv2.namedWindow("G",cv2.WINDOW_NORMAL)
cv2.imshow("G",G)
cv2.namedWindow("B",cv2.WINDOW_NORMAL)
cv2.imshow("B",B)

cv2.namedWindow("H",cv2.WINDOW_NORMAL)
cv2.imshow("H",H)
cv2.namedWindow("S",cv2.WINDOW_NORMAL)
cv2.imshow("S",S)
cv2.namedWindow("V",cv2.WINDOW_NORMAL)
cv2.imshow("V",V)

cv2.waitKey(0)
cv2.destroyAllWindows