import cv2
img1 = cv2.imread("1.jpeg")
img2 = cv2.imread("2.jpeg")
#concatenar las dos imagenes horizontalmente
dosimagenes = cv2.hconcat([img1,img2])#horizontal
cv2.namedWindow("Imagenes Concatenadas",cv2.WINDOW_NORMAL)
cv2.imshow("Imagenes Concatenadas",dosimagenes)
descarga = cv2.imwrite("Imagenes_Concatenadas.jpeg",dosimagenes)
cv2.waitKey(0)
cv2.destroyAllWindows()