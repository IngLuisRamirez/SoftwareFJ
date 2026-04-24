# ==================================================
# Archivo: excepciones.py
# Descripción:
# Aquí se crean las excepciones personalizadas
# para controlar errores específicos del sistema.
# ==================================================

# Clase base para todos los errores del sistema
class ErrorSistema(Exception):
    """Clase general de errores"""
    pass


# Error para datos inválidos del usuario
class ErrorValidacion(ErrorSistema):
    """Se lanza cuando un dato no cumple validaciones"""
    pass


# Error relacionado con reservas
class ErrorReserva(ErrorSistema):
    """Se lanza cuando ocurre un problema en reservas"""
    pass