from gestionar_txt import guardar_txt
from datetime import datetime

def historial(mensaje):
    accion = f"{mensaje} en la fecha de {datetime.now()}"
    print(accion)
    guardar_txt('historial.txt', accion)