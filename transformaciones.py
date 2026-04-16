from validaciones import validar_entero, validar_texto
from datetime import date
from gestionar_json import cargar, guardar
from logs import historial

def transformar_estado(e):
    return {1: 'Activo', 2: 'En reparación'}.get(e, 'Inactiva')

def transformar_tipo(t):
    return 'Residente' if t == 1 else 'Administrador'

def solicitar_fecha_inicio():
    return date(validar_entero('Año: '), validar_entero('Mes: '), validar_entero('Día: '))

def gestionar(id_herramienta, elemento):
    registros = cargar('herramientas.json')
    for h in registros:
        if h.get('id') == id_herramienta:
            if h.get('cantidad', 0) >= elemento.get('cantidad', 0):
                h['cantidad'] -= elemento['cantidad']
                elemento['estado'] = 'Aceptada'
                elemento['observaciones'] = 'Se aprueba la solicitud, NO olvides devolver la herramienta en su fecha destinada'
                print(f"Solicitud aceptada. Stock restante: {h['cantidad']} unidades.")
                guardar('herramientas.json', registros)
            else:
                elemento['estado'] = 'Rechazada'
                elemento['observaciones'] = 'Se rechaza por no haber stock disponible'
                print('No hay suficiente stock para gestionar esta solicitud.')
                historial('Se solicitó un préstamo pero fue rechazado por stock insuficiente')
            return

def rechazar(elemento):
    elemento['observaciones'] = validar_texto('Motivo del rechazo: ', 1, 100)
    elemento['estado'] = 'Rechazada'