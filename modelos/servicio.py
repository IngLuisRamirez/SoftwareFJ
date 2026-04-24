# ==================================================
# Archivo: servicio.py
# Descripción:
# Clase abstracta Servicio y clases derivadas.
# ==================================================

from abc import ABC, abstractmethod


# Clase abstracta Servicio
class Servicio(ABC):

    # Constructor general
    def __init__(self, nombre, tarifa):
        self.nombre = nombre
        self.tarifa = tarifa

    # Método abstracto que cada servicio debe redefinir
    @abstractmethod
    def calcular_costo(self, horas):
        pass


# ----------------------------------------------
# Servicio 1: Reserva de salas
# ----------------------------------------------
class ReservaSala(Servicio):

    # Polimorfismo: cálculo propio
    def calcular_costo(self, horas):
        return self.tarifa * horas


# ----------------------------------------------
# Servicio 2: Alquiler de equipos
# ----------------------------------------------
class AlquilerEquipo(Servicio):

    # Se cobra tarifa + cargo fijo
    def calcular_costo(self, horas):
        return (self.tarifa * horas) + 20


# ----------------------------------------------
# Servicio 3: Asesoría especializada
# ----------------------------------------------
class Asesoria(Servicio):

    # Se cobra con incremento del 10%
    def calcular_costo(self, horas):
        return (self.tarifa * horas) * 1.1