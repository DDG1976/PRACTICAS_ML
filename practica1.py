# Importa la librería OpenCV para trabajar con imágenes
import cv2

# Importa easygui y lo renombra como "ventana"
# Se usa para abrir ventanas gráficas simples (explorador de archivos)
import easygui as ventana    # funciona para abrir o cerrar ventanas

# Importa messagebox para mostrar ventanas emergentes de error
from tkinter import messagebox


# Lista de extensiones de imagen permitidas en el explorador
extension = ["*.jpg", "*.png", "*.jpeg", "*.gif"]


# Abre una ventana para que el usuario seleccione una imagen
# Devuelve la ruta completa del archivo seleccionado
ruta_imagen = ventana.fileopenbox(
    msg="Abrir Archivo",              # Mensaje que se muestra en la ventana
    title="Buscador de Imagenes",      # Título de la ventana
    default="",                        # Carpeta inicial (vacía = por defecto)
    filetypes=extension               # Tipos de archivos permitidos
)


# Verifica si el usuario cerró la ventana sin seleccionar un archivo
# Si no se selecciona imagen, ruta_imagen será None
if ruta_imagen is None:
    messagebox.showerror("Error", "No se seleccionó ninguna imagen")
    exit()  # Termina el programa para evitar errores


# Obtiene la extensión del archivo seleccionado
# Toma los últimos 4 caracteres de la ruta y los pasa a minúsculas
ext = ruta_imagen[len(ruta_imagen)-4:].lower()


# Verifica si la extensión corresponde a un formato de imagen válido
if ext in [".jpg", ".png", ".gif", "jpeg"]:
    print("Correcto")  # Mensaje en consola si el formato es válido


    # Lee la imagen desde la ruta usando OpenCV
    # La imagen se guarda como una matriz (array)
    imagen = cv2.imread(ruta_imagen)

    # Obtiene las dimensiones de la imagen original
    # alto = número de filas, ancho = número de columnas
    # _ representa los canales de color (BGR)
    alto, ancho, _ = imagen.shape


    # Crea una copia de la imagen original
    copia = imagen.copy()

    # Redimensiona la copia al 50% de su tamaño original
    # fx y fy indican el factor de escala en X y Y
    copia = cv2.resize(copia, (0, 0), fx=0.5, fy=0.5)


    # Obtiene las dimensiones de la imagen redimensionada
    alto2, ancho2, _ = copia.shape

    # Muestra las medidas de la copia en la consola
    print("Las medidas de la copia son:", alto2, ancho2)


    # Guarda la imagen redimensionada en un archivo llamado "copia.jpeg"
    cv2.imwrite("copia.jpeg", copia)


    # Muestra la imagen redimensionada en una ventana
    cv2.imshow("Imagen Copia", copia)

    # Muestra la imagen original en otra ventana
    cv2.imshow("Imagen", imagen)


    # Espera hasta que el usuario presione cualquier tecla
    cv2.waitKey(0)

    # Cierra todas las ventanas abiertas por OpenCV
    cv2.destroyAllWindows()


# Si el archivo no tiene una extensión válida
else:
    print("Error")  # Mensaje en consola
    messagebox.showerror("Error", "Formato de imagen no Valido")
