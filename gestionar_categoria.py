from validaciones import validar_menu, validar_texto, validar_entero
from gestionar_json import cargar, guardar, generar_id

ARCHIVO = 'categorias.json'

def _imprimir(e):
    print(f"\n  ID: {e.get('id','?')} | Categoría: {e.get('nombre','?')}")

def guardar_categoria():
    datos = cargar(ARCHIVO)
    datos.append({'id': generar_id(datos), 'nombre': validar_texto('Categoría: ', 1, 30)})
    guardar(ARCHIVO, datos)
    print('Categoría guardada.')

def listar_categoria():
    for e in cargar(ARCHIVO): _imprimir(e)

def buscar_categoria():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    id_ = validar_entero('ID a buscar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    _imprimir(e) if e else print(f'ID {id_} no encontrado.')

def validar_categoria(id_):
    datos = cargar(ARCHIVO)
    e = next((x for x in datos if x.get('id') == id_), None)
    return {'id': e['id'], 'categoria': e['nombre']} if e else False

def actualizar_categoria():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    listar_categoria()
    id_ = validar_entero('ID a actualizar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    if not e: return print(f'ID {id_} no encontrado.')
    op = validar_menu('1. Nombre\n2. Cancelar', 1, 2)
    if op == 1: e['nombre'] = validar_texto('Nueva categoría: ', 1, 20)
    guardar(ARCHIVO, datos)
    print('Actualizado.' if op == 1 else 'Cancelado.')

def eliminar_categoria():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    listar_categoria()
    id_ = validar_entero('ID a eliminar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    if not e: return print(f'ID {id_} no encontrado.')
    datos.remove(e)
    guardar(ARCHIVO, datos)
    print(f"{e.get('nombre')} eliminado.")