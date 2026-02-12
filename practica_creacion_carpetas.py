import os
import cv2

# Crear carpeta
carpeta = 'mi_carpeta'
os.makedirs(carpeta, exist_ok=True)

# Crear y guardar una imagen (ejemplo)
imagen = cv2.imread('imagenes_Concatenadas.jpeg')
cv2.imwrite(f'{carpeta}/Imagenes_Concatenadas.jpeg', imagen)

cv2.waitKey(0)
cv2.destroyAllWindows()
