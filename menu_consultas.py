from validaciones import validar_menu
from gestionar_consultas import stock_minimo, activos_completados, historial_usuarios, herramienta_mas_usada, usuario_mas_usado

def menu_reportes():
    while True:
        op = validar_menu('''
            REPORTES Y CONSULTAS
            1. Stock mínimo
            2. Solicitudes en proceso / completadas
            3. Historial por usuario
            4. Herramientas más usadas
            5. Usuarios con más préstamos
            6. Volver''', 1, 6)
        match op:
            case 1: stock_minimo()
            case 2: activos_completados()
            case 3: historial_usuarios()
            case 4: herramienta_mas_usada()
            case 5: usuario_mas_usado()
            case 6: break