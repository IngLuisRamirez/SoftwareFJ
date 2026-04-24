# ==================================================
# Archivo: logger.py
# Descripción:
# Guarda eventos y errores en un archivo logs.txt
# ==================================================

# Importamos fecha y hora actual
from datetime import datetime


# Función para registrar mensajes en logs.txt
def registrar_log(mensaje):
    # Abrimos el archivo en modo agregar (a)
    with open("logs.txt", "a", encoding="utf-8") as archivo:
        
        # Guardamos fecha + mensaje
        archivo.write(f"[{datetime.now()}] {mensaje}\n")