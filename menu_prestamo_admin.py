from validaciones import validar_menu
from gestionar_prestamo import gestionar_prestamo, buscar_prestamo, listar_prestamo, eliminar_prestamo
from logs import historial

def menu_prestamo_admin():
    while True:
        op = validar_menu('''
            GESTIÓN DE PRÉSTAMOS (ADMIN)
            1. Gestionar préstamo
            2. Buscar préstamo
            3. Listar préstamos
            4. Eliminar préstamo
            5. Volver''', 1, 5)
        match op:
            case 1: gestionar_prestamo(); historial('Se ha gestionado una solicitud de prestamo')
            case 2: buscar_prestamo()
            case 3: listar_prestamo()
            case 4: eliminar_prestamo(); historial('Se ha eliminado una solicitud de prestamo')
            case 5: break