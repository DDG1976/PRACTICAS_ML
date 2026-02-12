#PARTE 4 – Recorte Automático (ROI Central) (15 pts)
#De la imagen original de Mario y Luigi, cortarlos y genera cada imagen por separado y 
#guardarlas como mariosolo.jpg y luigisolo.jpg, haciendo lo mismo con yoshi en su imagen que aparece y guardarla como yoshisolo.jpg
import cv2
import numpy as np
#cargar imagen original de Mario y Luigi
img = cv2.imread("marioyluigi.jpg")
roi = cv2.selectROI("ROI",img)
# Extraer la región de interés (ROI) seleccionada
mario_luigi = img[
                    int(roi[1]):int(roi[1]+roi[3]),#esta coordenada es y
                    int(roi[0]):int(roi[0]+roi[2])#esta coordenada es x
]
#redimensionar
alto,ancho,_ = mario_luigi.shape
mario_luigi = cv2.resize(mario_luigi,(ancho,alto))
tecla = cv2.waitKey(0) & 0xFF
while(True):
    if cv2.waitKey(1) & 0xFF == ord('m'):
        cv2.imwrite("mariosolo.jpg", mario_luigi)
    if cv2.waitKey(1) & 0xFF == ord('l'):
        cv2.imwrite("luigisolo.jpg", mario_luigi)
    if cv2.waitKey(1) & 0xFF == ord('y'):
        cv2.imwrite("yoshisolo.jpg", mario_luigi)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Salir")
        break 
cv2.imshow("Recorte",mario_luigi)
cv2.destroyAllWindows()

