import cv2
import os
img = cv2.imread("descarga.jpeg")
roi = cv2.selectROI("ROI",img)
# Extraer la región de interés (ROI) seleccionada
nueva_imagen = img[
                    int(roi[1]):int(roi[1]+roi[3]),#esta coordenada es y
                    int(roi[0]):int(roi[0]+roi[2])#esta coordenada es x
                    ] 
#redimensionar
alto,ancho,_ = nueva_imagen.shape
nueva_imagen = cv2.resize(nueva_imagen,(ancho,alto))
#Crear Carpeta
carpeta = 'carpeta_2'
os.makedirs(carpeta, exist_ok=True)
cv2.imwrite(f'{carpeta}/recorte.jpeg', nueva_imagen)
#Mostrar imagen recortada
recorte = cv2.imread(f'{carpeta}/recorte.jpeg')
cv2.imshow("Recorte",recorte)
R,G,B = cv2.split(recorte)
while(True):
    if cv2.waitKey(1) & 0xFF == ord('a'):
        print("Presionaste la letra A")
        cv2.imshow("R",R)
    if cv2.waitKey(1) & 0xFF == ord('s'):
        print("Presionaste la letra S")
        cv2.imshow("G",G)
    if cv2.waitKey(1) & 0xFF == ord('d'):
        print("Presionaste la letra D")
        cv2.imshow("B",B)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Salir")
        break
                

#cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
#cv2.imshow("Imagen",img)
cv2.waitKey(0)
cv2.destroyAllWindows()