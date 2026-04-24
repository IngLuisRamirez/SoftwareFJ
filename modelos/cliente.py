# ==================================================
# Archivo: cliente.py
# Descripción:
# Clase Cliente con encapsulación y validaciones.
# ==================================================

# Importamos la clase base
from modelos.entidad import Entidad

# Importamos excepción personalizada
from utils.excepciones import ErrorValidacion


# Clase Cliente hereda de Entidad
class Cliente(Entidad):

    # Constructor
    def __init__(self, id, nombre, correo):
        # Llamamos constructor padre
        super().__init__(id)

        # Validar que el nombre no esté vacío
        if not nombre.strip():
            raise ErrorValidacion("El nombre no puede estar vacío")

        # Validar correo básico
        if "@" not in correo:
            raise ErrorValidacion("Correo inválido")

        # Atributos privados (__)
        self.__nombre = nombre
        self.__correo = correo

    # Implementación del método abstracto
    def mostrar_info(self):
        return f"Cliente: {self.__nombre} - {self.__correo}"

    # Getter para acceder al nombre
    @property
    def nombre(self):
        return self.__nombre