import cv2
#img = cv2.imread("descarga.jpeg",0)#Recomendable no hacerlo si se requiere la imagen original y escala de grises
img = cv2.imread("descarga.jpeg")
img2=img.copy()
img2 = cv2.cvtColor(img2,cv2.COLOR_BGR2GRAY)#cambia el color original de la imagen a gris
cv2.imwrite("gris.jpeg",img2)
img2 = cv2.imread("gris.jpeg")
#cv2.namedWindow("Copia en Gris",cv2.WINDOW_NORMAL)
#cv2.imshow("Copia Imagen Gris",img2)
#concatenar las matrices (existen 2 maneras de hacerlo que son Vertical y Horizontal)
dosimagenes = cv2.vconcat([img,img2])#vertical
dosimagenes2 = cv2.hconcat([img,img2])#horizontal
cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen",dosimagenes)
cv2.imshow("Imagen 2",dosimagenes2)
cv2.waitKey(0)
cv2.destroyAllWindows()