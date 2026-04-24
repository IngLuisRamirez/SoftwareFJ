# ==================================================
# Archivo: entidad.py
# Descripción:
# Clase abstracta base para entidades del sistema.
# ==================================================

# Importamos herramientas para clases abstractas
from abc import ABC, abstractmethod


# Clase abstracta
class Entidad(ABC):

    # Constructor
    def __init__(self, id):
        # Atributo protegido (_)
        self._id = id

    # Método obligatorio para clases hijas
    @abstractmethod
    def mostrar_info(self):
        pass