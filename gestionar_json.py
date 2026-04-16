import os, json

def cargar(archivo):
    try:
        if os.path.exists(archivo):
            with open(archivo, "r") as f:
                return json.load(f)
        return []
    except json.JSONDecodeError as e:
        print(e)

def guardar(archivo, datos):
    with open(archivo, "w") as f:
        json.dump(datos, f, indent=4)

def generar_id(datos):
    return 1 if not datos else datos[-1].get("id", 0) + 1