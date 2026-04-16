from validaciones import validar_menu
from gestionar_usuario import guardar_usuario, actualizar_usuario, listar_usuario, buscar_usuario, eliminar_usuario
from logs import historial

def menu_usuario():
    while True:
        op = validar_menu('''
            USUARIOS
            1. Registrar usuario
            2. Actualizar usuario
            3. Listar usuarios
            4. Buscar usuario
            5. Eliminar usuario
            6. Volver''', 1, 6)
        match op:
            case 1: guardar_usuario(); historial('Se ha creado un nuevo usuario')
            case 2: actualizar_usuario(); historial('Se ha actualizado un usuario')
            case 3: listar_usuario()
            case 4: buscar_usuario()
            case 5: eliminar_usuario(); historial('Se ha eliminado un usuario')
            case 6: break