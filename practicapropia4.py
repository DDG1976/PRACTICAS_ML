# Haremos un programa que encienda la Camara de la computadora y mediante el roi seleccionaremos en un recuadro lo que se capturara en una imagen para posteriormente 
#mostrarla en una ventana y guardarla
import cv2
import numpy as np
capturar_video = cv2.VideoCapture(0) # 0 para la cámara predeterminada, o puedes usar el índice de la cámara si tienes varias
while (capturar_video.isOpened()): # verificamos que la cámara se haya abierto correctamente 
    ret, frame = capturar_video.read() # leemos un frame de la cámara, ret es un booleano que indica si se leyó correctamente, frame es la imagen capturada
    if ret == True: # si se leyó correctamente el frame, continuamos con el procesamiento
        frame = cv2.flip(frame, 1) # opcional: volteamos la imagen horizontalmente para que se vea como un espejo, esto es útil para que el usuario se vea a sí mismo de manera más natural, puedes quitarlo si prefieres la imagen sin voltear
        roi = cv2.selectROI("Selecciona el area a recortar", frame) # seleccionamos el area a recortar con el mouse, esto es útil para que el usuario pueda seleccionar el area que desea recortar de manera interactiva, puedes quitarlo si prefieres seleccionar el area de manera fija
        nueva_imagen = frame[int(roi[1]):int(roi[1]+roi[3]), int(roi[0]):int(roi[0]+roi[2])] # recortamos la imagen utilizando las coordenadas del roi seleccionado, esto es útil para obtener solo la parte de la imagen que nos interesa y descartar el resto, puedes ajustar las coordenadas del roi para obtener diferentes partes de la imagen
        cv2.imshow("Imagen Recortada", nueva_imagen) # mostramos la imagen recortada en una ventana, esto es útil para verificar que el recorte se realizó correctamente y que se obtuvo la parte deseada de la imagen, puedes ajustar el tamaño de la ventana para mostrar la imagen de manera más clara
        if cv2.waitKey(0) & 0xFF == ord('s'): # esperamos a que se presione la tecla 's' para guardar la imagen recortada, esto es útil para que el usuario pueda decidir cuándo guardar la imagen después de verla, puedes cambiar la tecla por otra si lo deseas
            cv2.imwrite("imagen_recortada.jpg", nueva_imagen) # guardamos la imagen recortada con un nombre específico, esto es útil para almacenar la imagen en el disco y poder acceder a ella posteriormente, puedes cambiar el nombre del archivo o agregar una ruta si deseas guardarla en una ubicación específica
    else:
        break
capturar_video.release() # liberamos la cámara después de usarla, esto es importante para liberar los recursos del sistema y permitir que otras aplicaciones puedan acceder a la cámara si es necesario, puedes omitirlo si no necesitas liberar la cámara
cv2.destroyAllWindows() # cerramos todas las ventanas abiertas, esto es necesario para liberar los recursos utilizados por las ventanas y evitar que se queden abiertas en segundo plano, esto es especialmente importante si se van a abrir muchas ventanas o si se van a ejecutar varios programas que utilizan ventanas de OpenCV, puedes omitirlo si no necesitas cerrar las ventanas
