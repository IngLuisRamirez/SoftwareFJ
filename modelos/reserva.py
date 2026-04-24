# ==================================================
# Archivo: reserva.py
# Descripción:
# Manejo de reservas de clientes.
# ==================================================

from utils.excepciones import ErrorReserva


# Clase Reserva
class Reserva:

    # Constructor
    def __init__(self, cliente, servicio, horas):

        # Validar horas positivas
        if horas <= 0:
            raise ErrorReserva("La duración debe ser mayor a 0")

        # Guardamos datos
        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas

        # Estado inicial
        self.estado = "Pendiente"

    # Confirmar reserva
    def confirmar(self):
        self.estado = "Confirmada"

    # Cancelar reserva
    def cancelar(self):
        self.estado = "Cancelada"

    # Procesar reserva
    def procesar(self):
        # Calculamos costo según servicio
        costo = self.servicio.calcular_costo(self.horas)

        # Confirmamos automáticamente
        self.confirmar()

        return costo