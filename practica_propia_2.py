import cv2
import easygui as ventana
from tkinter import messagebox

#Tarea hacer que se guarden las Imagenes
extension = ["*.jpg", "*.png", "*.jpeg", "*.gif"]
Ruta_Imagen = ventana.fileopenbox(
    msg="Abrir Archivo",
    title="Busqueda de Imagenes",
    default="",
    filetypes=extension
)
if Ruta_Imagen is None:
    messagebox.showerror("Error", "No se seleccionó ninguna imagen")
    exit()  # Termina el programa para evitar errores

ext =Ruta_Imagen[len(Ruta_Imagen)-4:].lower() #Obtener extension de la imagen
if ext in [".jpg", ".png", ".gif", "jpeg"]:#Validar extension
    print("Correcto")
    #Procesamiento de la Imagen
    Imagen = cv2.imread(Ruta_Imagen)
    copia = Imagen.copy()
    imagen2 = cv2.cvtColor(copia,cv2.COLOR_BGR2HSV) #Conversion a HSV
    #Separacion de canales
    H,S,V = cv2.split(imagen2) #Separacion de canales HSV
    R,G,B = cv2.split(imagen2) #Separacion de canales RGB
    #Valores de la Imagen Original
    alto, ancho, _ = Imagen.shape
    print("Las medidas de la imagen original son:", alto, ancho) #Mostrar medidas de la imagen original
    #Copia de HSV
    copiaH = cv2.resize(H, (0, 0), fx=0.5, fy=0.5)
    copiaS = cv2.resize(S, (0, 0), fx=0.5, fy=0.5)
    copiaV = cv2.resize(V, (0, 0), fx=0.5, fy=0.5)
    # valores de HSV
    #H
    alto2, ancho2 = copiaH.shape
    print("Las medidas de la copia H son:", alto2, ancho2)
    
    #S
    alto3, ancho3 = copiaS.shape
    print("Las medidas de la copia S son:", alto3, ancho3)
    #V
    alto4, ancho4 = copiaV.shape
    print("Las medidas de la copia V son:", alto4, ancho4)
    #Mostrar Copias de HSV
    cv2.namedWindow("Imagen H",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagen H", copiaH)
    cv2.namedWindow("Imagen S",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagen S", copiaS)
    cv2.namedWindow("Imagen V",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagen V", copiaV)
    #Valores de RGB
    copiaR = cv2.resize(R, (0, 0), fx=0.5, fy=0.5)
    copiaG = cv2.resize(G, (0, 0), fx=0.5, fy=0.5)
    copiaB = cv2.resize(B, (0, 0), fx=0.5, fy=0.5)      
    #R
    alto5, ancho5 = copiaR.shape
    print("Las medidas de la copia R son:", alto5, ancho5)
    #G
    alto6, ancho6 = copiaG.shape
    print("Las medidas de la copia G son:", alto6, ancho6)
    #B
    alto7, ancho7 = copiaB.shape
    print("Las medidas de la copia B son:", alto7, ancho7)
    #Mostrar Copias de RGB
    cv2.namedWindow("Imagen R",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagen R", copiaR)
    cv2.namedWindow("Imagen G",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagen G", copiaG)
    cv2.namedWindow("Imagen B",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagen B", copiaB)
    #Mostrar Imagen Original
    cv2.namedWindow("Imagen Original",cv2.WINDOW_NORMAL)
    cv2.imshow("Imagen Original", Imagen)
    #Crear una Carpeta y guardar las imagenes
    import os
    carpeta = 'mi_carpeta'
    os.makedirs(carpeta, exist_ok=True)
    cv2.imwrite(f'{carpeta}/copiaH.jpeg', copiaH)
    cv2.imwrite(f'{carpeta}/copiaS.jpeg', copiaS)
    cv2.imwrite(f'{carpeta}/copiaV.jpeg', copiaV)
    cv2.imwrite(f'{carpeta}/copiaR.jpeg', copiaR)
    cv2.imwrite(f'{carpeta}/copiaG.jpeg', copiaG)
    cv2.imwrite(f'{carpeta}/copiaB.jpeg', copiaB)
else: #Extension no valida
    messagebox.showerror("Error", "Formato de imagen no válido")
    exit()    

cv2.waitKey(0)
cv2.destroyAllWindows

