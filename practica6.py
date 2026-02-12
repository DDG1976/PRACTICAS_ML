import cv2
import os
img1=cv2.imread("s.png")
img2=cv2.imread("b.png")
alto,ancho,_ = img1.shape
alto1,ancho1,_=img2.shape
if(alto+ancho)>(alto1+ancho1):
    img1 = cv2.resize(img1,(ancho1,alto1))
else:
    img1 = cv2.resize(img1,(ancho,alto))    
alpha = 0.9#influencia de la primera imagen
beta = 0.5#peso de la influencia de la segunda imagen
gamma = 0#valor de compensacion

resultado = cv2.addWeighted(img1,alpha,img2,beta,gamma) #esta funcion mezcla dos imagenes con los pesos dados y un valor de compensacion
cv2.imwrite("resultado.jpeg",resultado)
cv2.imread("resultado.jpeg")

cv2.imshow("resultado",resultado)
cv2.imshow("Imagen1",img1)
cv2.imshow("Imagen2",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()