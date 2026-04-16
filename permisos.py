from validaciones import validar_menu

CLAVES = {'admin': 'admin123', 'residente': 'residente123'}

def login():
    while True:
        op = validar_menu('''
            SISTEMA DE INICIO DE SESIÓN - Tu Amigo del Vecindario
            1. Administrador
            2. Residente
            3. Salir''', 1, 3)
        if op == 3:
            print('Sesión cerrada. ¡Hasta luego!'); return None
        perfil = 'admin' if op == 1 else 'residente'
        if input('Clave de acceso: ') == CLAVES[perfil]:
            return perfil
        print('Contraseña incorrecta. Intente de nuevo.')