from gestionar_json import cargar, guardar, generar_id
from validaciones import validar_entero, validar_texto, validar_menu
from transformaciones import transformar_tipo

ARCHIVO = 'usuarios.json'

def _imprimir(e):
    print(f"""
  ID: {e.get('id','?')} | {e.get('nombre','?')} {e.get('apellido','?')}
  Tel: {e.get('telefono','?')} | Dir: {e.get('direccion','?')} | Tipo: {e.get('tipo','?')}""")

def guardar_usuario():
    datos = cargar(ARCHIVO)
    datos.append({
        'id': generar_id(datos),
        'nombre': validar_texto('Nombre: ', 1, 30),
        'apellido': validar_texto('Apellido: ', 1, 30),
        'telefono': validar_entero('Teléfono: '),
        'direccion': validar_texto('Dirección: ', 1, 50),
        'tipo': transformar_tipo(validar_menu('1. Residente\n2. Administrador', 1, 2))
    })
    guardar(ARCHIVO, datos)
    print('Usuario guardado.')

def listar_usuario():
    for e in cargar(ARCHIVO): _imprimir(e)

def buscar_usuario():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    id_ = validar_entero('ID a buscar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    _imprimir(e) if e else print(f'ID {id_} no encontrado.')

def validar_usuario(id_):
    e = next((x for x in cargar(ARCHIVO) if x.get('id') == id_), None)
    return {k: e.get(k) for k in ('id', 'nombre', 'apellido', 'telefono', 'direccion')} if e else False

def actualizar_usuario():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    listar_usuario()
    id_ = validar_entero('ID a actualizar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    if not e: return print(f'ID {id_} no encontrado.')
    op = validar_menu('1. Nombre\n2. Apellido\n3. Teléfono\n4. Dirección\n5. Tipo\n6. Cancelar', 1, 6)
    match op:
        case 1: e['nombre'] = validar_texto('Nombre: ', 1, 20)
        case 2: e['apellido'] = validar_texto('Apellido: ', 1, 20)
        case 3: e['telefono'] = validar_entero('Teléfono: ')
        case 4: e['direccion'] = validar_texto('Dirección: ', 1, 50)
        case 5: e['tipo'] = transformar_tipo(validar_menu('1. Residente\n2. Administrador', 1, 2))
        case 6: return print('Cancelado.')
    guardar(ARCHIVO, datos)
    print('Usuario actualizado.')

def eliminar_usuario():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    listar_usuario()
    id_ = validar_entero('ID a eliminar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    if not e: return print(f'ID {id_} no encontrado.')
    datos.remove(e)
    guardar(ARCHIVO, datos)
    print(f"{e.get('nombre')} eliminado.")