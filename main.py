# ==================================================
# Archivo principal main.py
# 10 operaciones válidas e inválidas de prueba
# ==================================================

from modelos.cliente import Cliente
from modelos.servicio import ReservaSala, AlquilerEquipo, Asesoria
from modelos.reserva import Reserva
from utils.logger import registrar_log


# Listas internas
clientes = []
reservas = []


def separar():
    print("\n" + "=" * 50)


def prueba_1():
    """Cliente válido"""
    try:
        c = Cliente(1, "Luis", "luis@gmail.com")
        clientes.append(c)
        print("1) Cliente registrado:", c.mostrar_info())
        registrar_log("Prueba 1 exitosa")
    except Exception as e:
        print("1) Error:", e)


def prueba_2():
    """Cliente con nombre vacío"""
    try:
        c = Cliente(2, "", "correo@gmail.com")
        clientes.append(c)
    except Exception as e:
        print("2) Error esperado:", e)
        registrar_log(f"Prueba 2 error: {e}")


def prueba_3():
    """Cliente con correo inválido"""
    try:
        c = Cliente(3, "Ana", "anagmail.com")
        clientes.append(c)
    except Exception as e:
        print("3) Error esperado:", e)
        registrar_log(f"Prueba 3 error: {e}")


def prueba_4():
    """ReservaSala válida"""
    try:
        c = Cliente(4, "Carlos", "carlos@gmail.com")
        s = ReservaSala("Sala Ejecutiva", 50)
        r = Reserva(c, s, 2)

        total = r.procesar()
        reservas.append(r)

        print("4) Reserva exitosa - Total:", total)
        registrar_log("Prueba 4 exitosa")
    except Exception as e:
        print("4) Error:", e)


def prueba_5():
    """Reserva con horas negativas"""
    try:
        c = Cliente(5, "María", "maria@gmail.com")
        s = ReservaSala("Sala Básica", 30)
        r = Reserva(c, s, -2)
    except Exception as e:
        print("5) Error esperado:", e)
        registrar_log(f"Prueba 5 error: {e}")


def prueba_6():
    """Alquiler de equipos válido"""
    try:
        c = Cliente(6, "Pedro", "pedro@gmail.com")
        s = AlquilerEquipo("Portátil", 40)
        r = Reserva(c, s, 3)

        total = r.procesar()
        reservas.append(r)

        print("6) Alquiler exitoso - Total:", total)
        registrar_log("Prueba 6 exitosa")
    except Exception as e:
        print("6) Error:", e)


def prueba_7():
    """Asesoría válida"""
    try:
        c = Cliente(7, "Laura", "laura@gmail.com")
        s = Asesoria("Consultoría TI", 100)
        r = Reserva(c, s, 2)

        total = r.procesar()
        reservas.append(r)

        print("7) Asesoría exitosa - Total:", total)
        registrar_log("Prueba 7 exitosa")
    except Exception as e:
        print("7) Error:", e)


def prueba_8():
    """Cancelación de reserva"""
    try:
        c = Cliente(8, "Jorge", "jorge@gmail.com")
        s = ReservaSala("Sala VIP", 80)
        r = Reserva(c, s, 1)

        r.cancelar()
        print("8) Estado reserva:", r.estado)
        registrar_log("Prueba 8 exitosa")
    except Exception as e:
        print("8) Error:", e)


def prueba_9():
    """Error por división simulada"""
    try:
        x = 10 / 0
    except Exception as e:
        print("9) Error esperado:", e)
        registrar_log(f"Prueba 9 error: {e}")


def prueba_10():
    """Mostrar resumen final"""
    try:
        print("10) Clientes registrados:", len(clientes))
        print("10) Reservas realizadas:", len(reservas))
        registrar_log("Prueba 10 exitosa")
    except Exception as e:
        print("10) Error:", e)


# ==================================================
# Ejecutar las 10 pruebas
# ==================================================
separar()
prueba_1()

separar()
prueba_2()

separar()
prueba_3()

separar()
prueba_4()

separar()
prueba_5()

separar()
prueba_6()

separar()
prueba_7()

separar()
prueba_8()

separar()
prueba_9()

separar()
prueba_10()

separar()
print("Sistema ejecutado sin detenerse.")