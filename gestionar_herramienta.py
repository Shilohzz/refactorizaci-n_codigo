from gestionar_json import cargar, guardar, generar_id
from validaciones import validar_menu, validar_entero, validar_texto
from gestionar_categoria import validar_categoria, listar_categoria
from transformaciones import transformar_estado

ARCHIVO = 'herramientas.json'

def _imprimir(e):
    cat = e.get('categoria', {})
    print(f"""
  ID: {e.get('id','?')} | Nombre: {e.get('nombre','?')}
  Categoría: {cat.get('categoria','?')} (ID: {cat.get('id','?')})
  Cantidad: {e.get('cantidad','?')} | Estado: {e.get('estado','?')} | Precio: {e.get('precio','?')}""")

def _pedir_categoria():
    listar_categoria()
    id_ = validar_entero('ID categoría: ')
    while not validar_categoria(id_):
        id_ = validar_entero('Categoría no encontrada. Intente de nuevo: ')
    return validar_categoria(id_)

def guardar_herramienta():
    datos = cargar(ARCHIVO)
    e = {
        'id': generar_id(datos),
        'nombre': validar_texto('Nombre: ', 1, 20),
        'categoria': _pedir_categoria(),
        'cantidad': validar_entero('Cantidad disponible: '),
        'estado': transformar_estado(validar_menu('1. Activa\n2. Fuera de servicio\n3. Reparación', 1, 3)),
        'precio': validar_entero('Precio: ')
    }
    datos.append(e)
    guardar(ARCHIVO, datos)
    print('Herramienta guardada.')

def listar_herramienta():
    for e in cargar(ARCHIVO): _imprimir(e)

def validar_herramienta(id_):
    e = next((x for x in cargar(ARCHIVO) if x.get('id') == id_), None)
    if not e: return None
    return {k: e.get(k) for k in ('id', 'nombre', 'estado', 'precio', 'cantidad')} | \
           {'categoria': e.get('categoria', {}).get('categoria')}

def buscar_herramienta():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    id_ = validar_entero('ID a buscar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    _imprimir(e) if e else print(f'ID {id_} no encontrado.')

def actualizar_herramienta():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    listar_herramienta()
    id_ = validar_entero('ID a actualizar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    if not e: return print(f'ID {id_} no encontrado.')
    op = validar_menu('1. Nombre\n2. Categoría\n3. Estado\n4. Precio\n5. Cantidad\n6. Cancelar', 1, 6)
    match op:
        case 1: e['nombre'] = validar_texto('Nombre: ', 1, 20)
        case 2: e['categoria'] = _pedir_categoria()
        case 3: e['estado'] = transformar_estado(validar_menu('1. Activa\n2. Fuera de servicio\n3. Reparación', 1, 3))
        case 4: e['precio'] = validar_entero('Precio: ')
        case 5: e['cantidad'] = validar_entero('Cantidad: ')
        case 6: return print('Cancelado.')
    guardar(ARCHIVO, datos)
    print('Herramienta actualizada.')

def eliminar_herramienta():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    listar_herramienta()
    id_ = validar_entero('ID a eliminar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    if not e: return print(f'ID {id_} no encontrado.')
    datos.remove(e)
    guardar(ARCHIVO, datos)
    print(f"{e.get('nombre')} eliminada.")