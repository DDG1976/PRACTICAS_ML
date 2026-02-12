#Rangos de Colores
#Verde
#Verde claro(25,20,20)
#Verde oscuro(100.255,255)
#Azul
#Azul claro(100,100,20)
#Azul oscuro(125,255,255)
#Rojo
#Rojo claro1(0,100,20)
#Rojo oscuro1(5,255,255)
#Rojo claro2(175,100,20)
#rojo oscuro2(179,255,255)
#Amarillo
#Amarillo claro(15,100,20)
#Amarillo oscuro(45,255,255)
#blanco
#blanco claro(220,220,220)
#blanco oscuro(255,255,255)

import cv2
import numpy as np
img = cv2.imread("a.png")
cv2.putText(img,"Colores a Cambiar",#Texto
            (50,50),#posicion
            cv2.FONT_HERSHEY_SIMPLEX,#tipo de letra
            1,#tamaño
            (0,255,0),#color
            2)#grosor

hsv = cv2.cvtColor(img,cv2.COLOR_BGR2HSV)#convertir a espacio HSV
verde_claro = np.array([25,20,20])#definir rango de color verde
verde_oscuro = np.array([100,255,255])#definir rango de color verde
kernel = np.ones((7,7),np.uint8)
mascara = cv2.inRange(hsv,verde_claro,verde_oscuro)#crear mascara para el color verde
mascara = cv2.morphologyEx(mascara,cv2.MORPH_CLOSE,kernel)
mascara = cv2.morphologyEx(mascara,cv2.MORPH_OPEN,kernel)
resultado = cv2.bitwise_and(img,img,mask=mascara)#aplica la mascara a la imagen original
contorno,_ = cv2.findContours(mascara, #tipo de contorno
                              cv2.RETR_EXTERNAL,#modo de contorno
                              cv2.CHAIN_APPROX_SIMPLE)#metodo de contorno
for i in contorno:
    area = cv2.contourArea(i)#calcular area del contorno
    if area>500:#si el area es mayor a 500 pixeles
       cv2.drawContours(resultado,#imagen donde se dibujara el contorno
                        [i],#contorno a dibujar
                        -1,#indice del contorno
                        (255,0,0),#color del contorno
                        3)#grosor del contorno
       print(area)
       x,y,w,h = cv2.boundingRect(i)    #obtener coordenadas del rectangulo
       areas =f"Area: {int(area)}"      #texto a mostrar
       cv2.putText(resultado, areas,    #texto a mostrar
           (x, y-10),                   #posicion del texto
           cv2.FONT_HERSHEY_SIMPLEX,    # tipo de letra
           0.6,                         # tamaño del texto
           (0,0,255),                   # color del texto
           2)                           # grosor del texto
cv2.imshow("Imagen1",img)
cv2.imshow("HSV",hsv)
cv2.imshow("mascara",mascara)
cv2.imshow("Resultado",resultado)
cv2.waitKey(0)
cv2.destroyAllWindows()