import cv2
import numpy as np
#PARTE 2 – Cambio de Color por Segmentación (20 pts)
#Intercambiar los colores de Mario y Luigi y guardar el resultado de cambiodecolor1.jpg, de Nintendo cambiar el fondo de color y las letras, 
#guardar el resultado como cambiocolor2.jpg y a Yoshi ponerlo de azul y guardar el resultado como cambiocolor3.jpg    
#color de Mario y Luigi en las imagenes ya capturadas osea marioyluigi.jpg, logonintendo.jpg y yoshi.jpg
# cambiar el color de Mario y Luigi 
img1 = cv2.imread("marioyluigi.jpg")#cargar imagen
img2 = cv2.imread("logonintendo.jpg")#cargar imagen
img3 = cv2.imread("yoshi.jpg")#cargar imagen
hsv1 = cv2.cvtColor(img1, cv2.COLOR_BGR2HSV)#convertir a HSV
hssv2 = cv2.cvtColor(img2, cv2.COLOR_BGR2HSV)#convertir a HSV
hsv3 = cv2.cvtColor(img3, cv2.COLOR_BGR2HSV)#convertir a HSV
#colores de Mario y Luigi en HSV
# Mario: rojo claro1 : 0,100,20; rojo oscuro1: 5,255,255; rojo claro2: 175,100,20; rojo oscuro2: 179,255,255
# Luigi: verde claro1: 35,100,20; verde oscuro1: 85,255,255
rojo1 = np.array([0,100,20])
rojo2 = np.array([5,255,255])
rojo3 = np.array([175,100,20])
rojo4 = np.array([179,255,255])
verde1 = np.array([35,100,20])
verde2 = np.array([85,255,255])
kernel = np.ones((7,7),np.uint8)#kernel para operaciones morfologicas
#colores de Nintendo en HSV
cv2.namedWindow("Nintendo Original",cv2.WINDOW_NORMAL)#crear ventanas
cv2.imshow("Nintendo Original", img2)
#mascaras para Nintendo
Fondo1 = np.array([0,100,20])
Fondo2= np.array([5,255,255])
Fondo3 = np.array([175,100,20])
Fondo4 = np.array([179,255,255])
Letra1 = np.array([179,40,255])
Letra2 = np.array([0,0,200])
mascara_fondo1 = cv2.inRange(hssv2, Fondo1, Fondo2)
mascara_fondo2 = cv2.inRange(hssv2, Fondo3, Fondo4)
mascara_letra = cv2.inRange(hssv2, Letra1, Letra2)
mascara_fondo = cv2.add(mascara_fondo1, mascara_fondo2)
#operaciones morfologicas para limpiar las mascaras
mascara_fondo = cv2.morphologyEx(mascara_fondo, cv2.MORPH_CLOSE, kernel)
mascara_fondo = cv2.morphologyEx(mascara_fondo, cv2.MORPH_OPEN, kernel)
mascara_letra = cv2.morphologyEx(mascara_letra, cv2.MORPH_CLOSE, kernel)
mascara_letra = cv2.morphologyEx(mascara_letra, cv2.MORPH_OPEN, kernel)
#mascaras para Mario y Luigi
# mascara para Mario
mascara_rojo1 = cv2.inRange(hsv1, rojo1, rojo2)
mascara_rojo2 = cv2.inRange(hsv1, rojo3, rojo4)
mascaraRojo = cv2.add(mascara_rojo1, mascara_rojo2)
# mascara para Luigi
mascaraVerde = cv2.inRange(hsv1, verde1, verde2)
#operaciones morfologicas para limpiar las mascaras
mascaraRojo = cv2.morphologyEx(mascaraRojo, cv2.MORPH_CLOSE, kernel)
mascaraRojo = cv2.morphologyEx(mascaraRojo, cv2.MORPH_OPEN, kernel)
mascaraVerde = cv2.morphologyEx(mascaraVerde, cv2.MORPH_CLOSE, kernel)
mascaraVerde = cv2.morphologyEx(mascaraVerde, cv2.MORPH_OPEN, kernel)
resultado = cv2.bitwise_and(img1, img1, mask=mascaraRojo)#aplicar mascara de Mario
resultado[mascaraRojo > 0] = (0,255,0) #verde para Mario
resultado[mascaraVerde > 0] = (0,0,255) #rojo para Luigi
resultado_nintendo = img2.copy()#copiar imagen de Nintendo
resultado_nintendo[mascara_fondo > 0] = (255,0,0) #azul para el fondo
resultado_nintendo[mascara_letra > 0] = (0,0,255) #amarillo para las letras
cv2.namedWindow("Nintendo Cambiado",cv2.WINDOW_NORMAL)#crear ventanas
cv2.imshow("Nintendo Cambiado", resultado_nintendo)
cv2.imwrite("cambiocolor2.jpg", resultado_nintendo)
cv2.namedWindow("Mario y Luigi Original",cv2.WINDOW_NORMAL)#crear ventanas
cv2.imshow("Mario y Luigi Original", img1)
cv2.namedWindow("Cambio de color Mario y Luigi",cv2.WINDOW_NORMAL)#crear ventanas
cv2.imwrite("cambiodecolor1.jpg", resultado)
cv2.imshow("Cambio de color Mario y Luigi", resultado)
cv2.waitKey(0)
cv2.destroyAllWindows()