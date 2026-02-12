import cv2
import numpy as np
img = cv2.imread("a11.png")
hsv= cv2.cvtColor(img,cv2.COLOR_BGR2HSV)#convertir a espacio HSV
#Rangos de Colores
#Verde
verde_claro = np.array([25,20,20])#definir rango de color verde
verde_oscuro = np.array([100,255,255])#definir rango de color verde
#Azul
Azul_claro = np.array([100,100,20]) #definir rango de color azul
Azul_oscuro = np.array([125,255,255]) #definir rango de color azul oscuro
#rojo
rojo_claro1 = np.array([0,100,20]) #definir rango de color rojo claro 1
rojo_oscuro1 = np.array([5,255,255]) #definir rango de color rojo oscuro 1
rojo_claro2 = np.array([175,100,20]) #definir rango de color rojo claro 2
rojo_oscuro2 = np.array([179,255,255]) #definir rango de color rojo oscuro 2
#creacion de kernel
kernel = np.ones((7,7),np.uint8)#crear kernel para operaciones morfologicas
#Crear mascaras para cada color
mascaraazul = cv2.inRange(hsv,Azul_claro,Azul_oscuro)#crear mascara para el color azul
mascaraverde = cv2.inRange(hsv,verde_claro,verde_oscuro)#crear mascara para el color verde
mascararojo1 = cv2.inRange(hsv,rojo_claro1,rojo_oscuro1)#crear mascara para el color rojo claro 1
mascararojo2 = cv2.inRange(hsv,rojo_claro2,rojo_oscuro2)#crear mascara para el color rojo claro 2
#Union de las mascaras de rojo
mascararojo = cv2.add(mascararojo1,mascararojo2)
#Union de las tres mascaras
mascara = cv2.add(mascaraverde,mascaraazul)
mascara = cv2.add(mascara,mascararojo)
#mascara = cv2.add(mascaraazul,mascararojo)
#morfologia de mascaras 
mascara = cv2.morphologyEx(mascara,cv2.MORPH_CLOSE,kernel)#cerrar huecos en la mascara
mascara = cv2.morphologyEx(mascara,cv2.MORPH_OPEN,kernel)#esta parte elimina ruido en la mascara haciendo una apertura en la imagen y luego cerrando los huecos
#esto ayuda a mejorar la deteccion de contornos y objetos en la imagen
resultado = cv2.bitwise_and(img,img,mask=mascara)#esta parte aplica la mascara a la imagen original haciendo que los colores fuera del rango se vuelvan negros
resultado[mascara>0]=(255,0,0)#si la mascara es mayor a 0, cambiar el color a azul
#guardamos la imagen resultado
cv2.imwrite("mascara.png",resultado)
#union de la mascara con la imagen original
alpha = 0.9#influencia de la primera imagen
beta = 0.9#peso de la influencia de la segunda imagen
gamma = 0#valor de compensacion
Union = cv2.addWeighted(img,alpha,resultado,beta,gamma) #esta funcion mezcla dos imagenes con los pesos dados y un valor de compensacion
cv2.imshow("Union",Union) #mostrar la imagen unida
cv2.imshow("Mascara",resultado)#mostrar la mascara aplicada
cv2.imshow("Imagen1", img)#mostrar la imagen original
cv2.waitKey(0)# esperar a que se presione una tecla
cv2.destroyAllWindows()#cerrar todas las ventanas abiertas