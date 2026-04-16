from validaciones import validar_menu
from gestionar_categoria import guardar_categoria, actualizar_categoria, listar_categoria, buscar_categoria, eliminar_categoria
from logs import historial

def menu_categoria():
    while True:
        op = validar_menu('''
            CATEGORÍAS
            1. Registrar categoría
            2. Actualizar categoría
            3. Listar categorías
            4. Buscar categoría
            5. Eliminar categoría
            6. Volver''', 1, 6)
        match op:
            case 1: guardar_categoria(); historial('Se ha creado una nueva categoria')
            case 2: actualizar_categoria(); historial('Se ha actualizado una categoria')
            case 3: listar_categoria()
            case 4: buscar_categoria()
            case 5: eliminar_categoria(); historial('Se ha eliminado una categoria')
            case 6: break