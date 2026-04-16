from validaciones import validar_menu
from gestionar_herramienta import guardar_herramienta, actualizar_herramienta, listar_herramienta, buscar_herramienta, eliminar_herramienta
from logs import historial

def menu_herramienta():
    while True:
        op = validar_menu('''
            HERRAMIENTAS
            1. Registrar herramienta
            2. Actualizar herramienta
            3. Listar herramientas
            4. Buscar herramienta
            5. Eliminar herramienta
            6. Volver''', 1, 6)
        match op:
            case 1: guardar_herramienta(); historial('Se ha registrado una herramienta nueva')
            case 2: actualizar_herramienta(); historial('Se ha actualizado una herramienta')
            case 3: listar_herramienta()
            case 4: buscar_herramienta()
            case 5: eliminar_herramienta(); historial('Se ha eliminado una herramienta')
            case 6: break