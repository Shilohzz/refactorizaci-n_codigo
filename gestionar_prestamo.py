from gestionar_json import cargar, guardar, generar_id
from gestionar_usuario import listar_usuario, validar_usuario
from gestionar_herramienta import listar_herramienta, validar_herramienta
from validaciones import validar_entero, validar_menu
from transformaciones import solicitar_fecha_inicio, gestionar, rechazar
from datetime import timedelta

ARCHIVO = 'prestamos.json'

def _imprimir(e):
    u = e.get('usuario', {})
    h = e.get('herramienta', {})
    print(f"""
  ID: {e.get('id','?')} | Usuario: {u.get('nombre','?')} (ID: {u.get('id','?')})
  Herramienta: {h.get('nombre','?')} (ID: {h.get('id','?')})
  Inicio: {e.get('fecha_inicio','?')} | Entrega: {e.get('fecha_final','?')}
  Cantidad: {e.get('cantidad','?')} | Estado: {e.get('estado','?')} | Obs: {e.get('observaciones','?')}""")

def _pedir_usuario():
    listar_usuario()
    id_ = validar_entero('ID usuario: ')
    while not validar_usuario(id_):
        id_ = validar_entero('Usuario no encontrado. Intente de nuevo: ')
    return validar_usuario(id_)

def _pedir_herramienta():
    listar_herramienta()
    id_ = validar_entero('ID herramienta: ')
    while not validar_herramienta(id_):
        id_ = validar_entero('Herramienta no encontrada. Intente de nuevo: ')
    return validar_herramienta(id_)

def guardar_prestamo():
    datos = cargar(ARCHIVO)
    fecha_inicio = solicitar_fecha_inicio()
    dias = validar_entero('Días de uso: ')
    e = {
        'id': generar_id(datos),
        'usuario': _pedir_usuario(),
        'herramienta': _pedir_herramienta(),
        'cantidad': validar_entero('Cantidad a solicitar: '),
        'fecha_inicio': str(fecha_inicio),
        'fecha_final': str(fecha_inicio + timedelta(days=dias)),
        'estado': 'En proceso',
        'observaciones': 'Pendiente'
    }
    datos.append(e)
    guardar(ARCHIVO, datos)
    print(f"Préstamo guardado. Su ID es {e['id']}. Guárdelo para seguimiento.")

def listar_prestamo():
    for e in cargar(ARCHIVO): _imprimir(e)

def consultar_prestamo():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    id_ = validar_entero('ID de usuario: ')
    resultados = [e for e in datos if e.get('usuario', {}).get('id') == id_]
    if resultados:
        for e in resultados: _imprimir(e)
    else:
        print(f'No se encontraron préstamos para el usuario {id_}.')

def buscar_prestamo():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    id_ = validar_entero('ID a buscar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    _imprimir(e) if e else print(f'ID {id_} no encontrado.')

def gestionar_prestamo():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    listar_prestamo()
    id_ = validar_entero('ID del préstamo a gestionar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    if not e: return print(f'ID {id_} no encontrado.')
    op = validar_menu('1. Gestionar\n2. Rechazar', 1, 2)
    if op == 1:
        gestionar(e.get('herramienta', {}).get('id'), e)
    else:
        rechazar(e)
    guardar(ARCHIVO, datos)

def eliminar_prestamo():
    datos = cargar(ARCHIVO)
    if not datos: return print('Sin registros.')
    listar_prestamo()
    id_ = validar_entero('ID a eliminar: ')
    e = next((x for x in datos if x.get('id') == id_), None)
    if not e: return print(f'ID {id_} no encontrado.')
    datos.remove(e)
    guardar(ARCHIVO, datos)
    print('Préstamo eliminado.')