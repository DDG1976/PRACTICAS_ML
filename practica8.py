import cv2
import numpy as np
img = cv2.imread("a1.png")
cv2.putText(img, "colores a cambiar", 
            (10,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            2,
            (0,0,255),
            2)

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
#rojo claro1 : 0,100,20
#rojo oscuro1: 5,255,255
#rojo claro2: 175,100,20
#rojo oscuro2: 179,255,255
rojo1 = np.array([0,100,20]) 
rojo2 = np.array([5,255,255])
rojo3 = np.array([175,100,20])
rojo4 = np.array([179,255,255])
kernel = np.ones((7,7),np.uint8)

mascara1 = cv2.inRange(hsv, rojo1, rojo2) # mascara para el primer rango de rojo
mascara2 = cv2.inRange(hsv, rojo3, rojo4)# mascara para el segundo rango de rojo
mascara = cv2.add(mascara1, mascara2)# sumamos las dos mascaras para obtener una mascara completa de rojo
mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, kernel) # cerramos los huecos en la mascara
mascara = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel) # abrimos la mascara para eliminar el ruido

resultado = cv2.bitwise_and(img, img, mask=mascara) # aplicamos la mascara a la imagen original para obtener solo las partes rojas
contorno,_ = cv2.findContours(mascara, cv2.RETR_EXTERNAL, # encontramos los contornos de las partes rojas en la mascara
                              cv2.CHAIN_APPROX_SIMPLE) 
for i in contorno: # iteramos sobre cada contorno encontrado
    area = cv2.contourArea(i) # calculamos el area del contorno para filtrar los contornos pequeños
    if area > 500: # si el area es mayor a 500, consideramos que es un contorno valido
        cv2.drawContours(resultado, [i], # dibujamos el contorno en la imagen de resultado
                         -1,(255,0,0),3) # -1 para dibujar todos los contornos, (255,0,0) para dibujar el contorno en azul, 3 para el grosor del contorno
        print(area) # imprimimos el area del contorno en la consola
        x,y,w,h = cv2.boundingRect(i) # obtenemos las coordenadas del rectangulo que encierra el contorno para colocar el texto del area
        areas = f"Area: {int(area)}" # creamos el texto que muestra el area del contorno, convertimos el area a entero para mostrar solo el numero sin decimales
        cv2.putText(resultado, areas, # colocamos el texto del area en la imagen de resultado
                    (x,y-10), # colocamos el texto justo encima del rectangulo que encierra el contorno, por eso usamos y-10 para subir el texto un poco
                    cv2.FONT_HERSHEY_SIMPLEX, # tipo de letra para el texto del area
                    0.5, (255,0,0),2) # escala del texto, color del texto (azul) y grosor del texto
        
        
cv2.imshow("Resultado", resultado) 
cv2.imshow("Mascara", mascara) 
cv2.imshow("HSV", hsv) 
cv2.imshow("Imagen1", img) 
cv2.waitKey(0) 
cv2.destroyAllWindows()