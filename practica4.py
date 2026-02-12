import cv2
img = cv2.imread("descarga (1).jpeg")
alto,ancho,_ = img.shape
#aqui procederemos a dividir la imagen a la mitad de manera horizontal
parte=img[0:alto,0:int(ancho/2)]
parte2=img[0:alto,int(ancho/2):ancho]
#parte2=img[0:int(alto/2),0:ancho]
#parte=img[0:20,0:]
#parte 1
cv2.imwrite("Parte1.jpeg",parte)
parte=cv2.imread("Parte1.jpeg")
cv2.namedWindow("Parte1",cv2.WINDOW_NORMAL)
cv2.imshow("Parte1",parte)
#parte 2
cv2.imwrite("Parte2.jpeg",parte2)
parte2=cv2.imread("Parte2.jpeg")
#concatenar la parte 1 y 2 junto a la imagen original en una sola ventana
dosimagenes = cv2.hconcat([parte,img,parte2])
cv2.namedWindow("Partes Concatenadas",cv2.WINDOW_NORMAL)
cv2.imshow("Partes Concatenadas", dosimagenes)

cv2.namedWindow("Parte2",cv2.WINDOW_NORMAL)
cv2.imshow("Parte2",parte2)
cv2.namedWindow("Imagen",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen",img)
cv2.waitKey(0)
cv2.destroyAllWindows()