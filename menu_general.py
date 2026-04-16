from validaciones import validar_menu
from gestionar_json import cargar
from logs import historial
from permisos import login
from menu_categoria import menu_categoria
from menu_herramientas import menu_herramienta
from menu_usuario import menu_usuario
from menu_prestamo_admin import menu_prestamo_admin
from menu_prestamo_residente import menu_prestamo_residente
from menu_consultas import menu_reportes

_ADIOS = '\nSesión cerrada. ¡Hasta luego, vecino!\n'

def menu_general():
    permiso = login()
    if not permiso: return

    while True:
        if permiso == 'admin':
            op = validar_menu('''
                BIENVENIDO, ADMIN - Tu Amigo del Vecindario
                1. Gestionar Herramientas
                2. Gestionar Categorías
                3. Gestionar Usuarios
                4. Gestionar Préstamos
                5. Consultar Reportes
                6. Salir''', 1, 6)
            match op:
                case 1:
                    if not cargar('categorias.json'):
                        print('Debe ingresar al menos una categoría antes de gestionar herramientas.')
                        historial('Intento de registro de herramienta sin categorias')
                    else: menu_herramienta()
                case 2: menu_categoria()
                case 3: menu_usuario()
                case 4:
                    if not cargar('usuarios.json') or not cargar('herramientas.json'):
                        print('Debe haber usuarios y herramientas registradas para gestionar préstamos.')
                        historial('Intento de gestión de préstamo sin usuarios o herramientas')
                    else: menu_prestamo_admin()
                case 5:
                    if not cargar('prestamos.json') or not cargar('herramientas.json'):
                        print('No hay registros suficientes para generar reportes.')
                        historial('Intento de consulta de reporte sin registros')
                    else: menu_reportes()
                case 6: print(_ADIOS); break
        else:
            op = validar_menu('''
                BIENVENIDO, VECINO - Tu Amigo del Vecindario
                1. Gestionar Préstamos
                2. Salir''', 1, 2)
            match op:
                case 1:
                    if not cargar('usuarios.json') or not cargar('herramientas.json'):
                        print('No hay usuarios o herramientas registradas. Contacte al administrador.')
                        historial('Intento de préstamo sin registros de usuarios y herramientas')
                    else: menu_prestamo_residente()
                case 2: print(_ADIOS); break