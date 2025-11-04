import os
import shutil

#Se declara la carpeta fuente
CARPETA_FUENTE = "/Users/alexa/Downloads"

#Se genera los destinos con las extenciones que deben de tener
DESTINOS = {
    "Imagenes": [".jpg",".jpeg",".png",".gif"],
    "PDFs": [".pdf"],
    "Documentos":[".doc",".docx",".txt",".pptx"],
    "Musica": [".mp3", ".wav"],
    "Comprimidos":[".zip",".rar",".gz"]
}

#Se comprueba que las carpetas existan, si no se crear
def crear_carpeta(ruta_carpeta):
    if not os.path.exists(ruta_carpeta):
        os.mkdir(ruta_carpeta)
        print(f"Carpeta creada: {ruta_carpeta} ")


#Declaracion de la organizacion
def organizar_archivos():
    for nombre_archivo in os.listdir(CARPETA_FUENTE):
        ruta_completa_archivo = os.path.join(CARPETA_FUENTE, nombre_archivo)

        if os.path.isdir(ruta_completa_archivo):
            continue

        nombre, extension = os.path.splitext(nombre_archivo)
        extension = extension.lower()
#Mover los objetos
        movido = False
        for nombre_carpeta, extensiones in DESTINOS.items():
            if extension in extensiones:
                ruta_carpeta_destino = os.path.join(CARPETA_FUENTE, nombre_carpeta)

                crear_carpeta(ruta_carpeta_destino)

                ruta_final_archivo = os.path.join(ruta_carpeta_destino, nombre_archivo)

                shutil.move(ruta_completa_archivo, ruta_final_archivo)
                print(f"movido: {nombre_archivo} -> {nombre_carpeta}")
                movido = True
                break

if __name__ == "__main__":
    organizar_archivos()
    print("¡Organización completada!")
