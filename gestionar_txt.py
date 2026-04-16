import os

def cargar_txt(archivo):
    try:
        if os.path.exists(archivo):
            with open(archivo, "r", encoding="utf-8") as f:
                return f.read()
        return ""
    except Exception as e:
        print(f'{e}, Error al cargar txt')

def guardar_txt(archivo, mensaje):
    with open(archivo, "a", encoding="utf-8") as f:
        f.write(mensaje + "\n")