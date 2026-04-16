from validaciones import validar_menu
from gestionar_prestamo import guardar_prestamo, consultar_prestamo

def menu_prestamo_residente():
    while True:
        op = validar_menu('''
            MIS PRÉSTAMOS
            1. Solicitar préstamo
            2. Consultar mis préstamos
            3. Volver''', 1, 3)
        match op:
            case 1: guardar_prestamo()
            case 2: consultar_prestamo()
            case 3: break