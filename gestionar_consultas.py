from gestionar_json import cargar
from validaciones import validar_menu, validar_entero

def _imprimir_prestamo(e):
    u, h = e.get('usuario', {}), e.get('herramienta', {})
    print(f"""
  ID: {e.get('id','?')} | Usuario: {u.get('nombre','?')} (ID: {u.get('id','?')})
  Herramienta: {h.get('nombre','?')} (ID: {h.get('id','?')})
  Inicio: {e.get('fecha_inicio','?')} | Entrega: {e.get('fecha_final','?')}
  Estado: {e.get('estado','?')} | Obs: {e.get('observaciones','?')}""")

def stock_minimo():
    datos = cargar('herramientas.json')
    if not datos: return print('Sin registros.')
    stock = validar_entero('Stock mínimo a buscar: ')
    encontrados = [e for e in datos if e.get('cantidad', 0) <= stock]
    if encontrados:
        for e in encontrados:
            cat = e.get('categoria', {})
            print(f"""
  ID: {e.get('id','?')} | Nombre: {e.get('nombre','?')}
  Categoría: {cat.get('categoria','?')} (ID: {cat.get('id','?')})
  Cantidad: {e.get('cantidad','?')} | Estado: {e.get('estado','?')} | Precio: {e.get('precio','?')}""")
    else:
        print(f'No hay herramientas con stock <= {stock}.')

def activos_completados():
    datos = cargar('prestamos.json')
    if not datos: return print('Sin registros.')
    op = validar_menu('1. En proceso\n2. Completados', 1, 2)
    estados = ['En proceso'] if op == 1 else ['Aceptada', 'Rechazada']
    encontrados = [e for e in datos if e.get('estado') in estados]
    if encontrados:
        for e in encontrados: _imprimir_prestamo(e)
    else:
        print('No se encontraron préstamos con ese estado.')

def historial_usuarios():
    datos = cargar('prestamos.json')
    if not datos: return print('Sin registros.')
    id_ = validar_entero('ID de usuario: ')
    encontrados = [e for e in datos if e.get('usuario', {}).get('id') == id_]
    for e in encontrados: _imprimir_prestamo(e)

def herramienta_mas_usada():
    prestamos = cargar('prestamos.json')
    if not prestamos: return print('Sin registros.')
    for h in cargar('herramientas.json'):
        cnt = sum(1 for p in prestamos if p['herramienta']['id'] == h['id'])
        if cnt: print(f"{h['id']}, {h['nombre']} = {cnt}")

def usuario_mas_usado():
    prestamos = cargar('prestamos.json')
    if not prestamos: return print('Sin registros.')
    for u in cargar('usuarios.json'):
        cnt = sum(1 for p in prestamos if p['usuario']['id'] == u['id'])
        if cnt: print(f"{u['id']}, {u['nombre']} {u['apellido']} = {cnt}")