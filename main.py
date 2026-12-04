from entidades import Cliente
from servicios import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reserva import Reserva

from excepciones import (
    ClienteInvalidoError,
    ServicioInvalidoError,
    ServicioNoDisponibleError,
    ReservaInvalidaError,
    OperacionNoPermitidaError,
    CalculoCostoError
)


def separador(titulo):
    print("\n" + "=" * 60)
    print(titulo)
    print("=" * 60)


clientes = []
servicios = []
reservas = []


# OPERACIÓN 1 - Cliente válido
separador("OPERACIÓN 1 - REGISTRO DE CLIENTE VÁLIDO")

try:
    cliente1 = Cliente(
        "C001",
        "Julian Rodriguez",
        "julian@email.com",
        "3001234567"
    )

    clientes.append(cliente1)

except ClienteInvalidoError as error:
    print("Error:", error)

else:
    print(cliente1.mostrar_informacion())


# OPERACIÓN 2 - Cliente con correo inválido
separador("OPERACIÓN 2 - CLIENTE CON CORREO INVÁLIDO")

try:
    cliente2 = Cliente(
        "C002",
        "Carlos Perez",
        "correo_invalido",
        "3019876543"
    )

    clientes.append(cliente2)

except ClienteInvalidoError as error:
    print("Error controlado:", error)


# OPERACIÓN 3 - Cliente con teléfono inválido
separador("OPERACIÓN 3 - CLIENTE CON TELÉFONO INVÁLIDO")

try:
    cliente3 = Cliente(
        "C003",
        "Laura Gomez",
        "laura@email.com",
        "ABC123"
    )

    clientes.append(cliente3)

except ClienteInvalidoError as error:
    print("Error controlado:", error)


# OPERACIÓN 4 - Crear una sala válida
separador("OPERACIÓN 4 - CREACIÓN DE SALA VÁLIDA")

try:
    sala = ReservaSala(
        "S001",
        "Sala Ejecutiva",
        50000,
        12
    )

    servicios.append(sala)

except ServicioInvalidoError as error:
    print("Error:", error)

else:
    print(sala.describir_servicio())


# OPERACIÓN 5 - Servicio con precio inválido
separador("OPERACIÓN 5 - SERVICIO CON PRECIO INVÁLIDO")

try:
    equipo_invalido = AlquilerEquipo(
        "S002",
        "Computador",
        -20000,
        "Portátil"
    )

    servicios.append(equipo_invalido)

except ServicioInvalidoError as error:
    print("Error controlado:", error)


# OPERACIÓN 6 - Crear servicios válidos
separador("OPERACIÓN 6 - CREACIÓN DE SERVICIOS VÁLIDOS")

try:
    equipo = AlquilerEquipo(
        "S003",
        "Laptop Dell",
        30000,
        "Portátil"
    )

    asesoria = AsesoriaEspecializada(
        "S004",
        "Consultoría de Software",
        80000,
        "Desarrollo de Software"
    )

    servicios.extend([equipo, asesoria])

except ServicioInvalidoError as error:
    print("Error:", error)

else:
    print(equipo.describir_servicio())
    print(asesoria.describir_servicio())


# OPERACIÓN 7 - Reserva válida
separador("OPERACIÓN 7 - CREACIÓN Y CONFIRMACIÓN DE RESERVA")

try:
    reserva1 = Reserva(
        cliente1,
        sala,
        3
    )

    reservas.append(reserva1)

    print(reserva1.confirmar())
    print(reserva1.mostrar_reserva())

except (
    ReservaInvalidaError,
    ServicioNoDisponibleError,
    OperacionNoPermitidaError
) as error:

    print("Error controlado:", error)


# OPERACIÓN 8 - Procesar reserva con impuesto y descuento
separador("OPERACIÓN 8 - PROCESAMIENTO DE RESERVA")

try:
    costo = reserva1.procesar(
        impuesto=19,
        descuento=10
    )

except (
    ReservaInvalidaError,
    CalculoCostoError
) as error:

    print("Error controlado:", error)

else:
    print(f"Costo final de la reserva: ${costo}")
    print(reserva1.mostrar_reserva())


# OPERACIÓN 9 - Reserva con duración inválida
separador("OPERACIÓN 9 - RESERVA CON DURACIÓN INVÁLIDA")

try:
    reserva_invalida = Reserva(
        cliente1,
        equipo,
        -5
    )

except ReservaInvalidaError as error:
    print("Error controlado:", error)


# OPERACIÓN 10 - Servicio no disponible
separador("OPERACIÓN 10 - SERVICIO NO DISPONIBLE")

try:
    asesoria.cambiar_disponibilidad(False)

    reserva2 = Reserva(
        cliente1,
        asesoria,
        2
    )

    reservas.append(reserva2)

    reserva2.confirmar()

except (
    ServicioNoDisponibleError,
    ReservaInvalidaError,
    OperacionNoPermitidaError
) as error:

    print("Error controlado:", error)


# OPERACIÓN 11 - Cancelación correcta
separador("OPERACIÓN 11 - CANCELACIÓN DE RESERVA")

try:
    reserva3 = Reserva(
        cliente1,
        equipo,
        2
    )

    reservas.append(reserva3)

    print(reserva3.confirmar())
    print(reserva3.cancelar())

except Exception as error:
    print("Error controlado:", error)

else:
    print(reserva3.mostrar_reserva())


# OPERACIÓN 12 - Intentar cancelar dos veces
separador("OPERACIÓN 12 - OPERACIÓN NO PERMITIDA")

try:
    reserva3.cancelar()

except OperacionNoPermitidaError as error:
    print("Error controlado:", error)


# POLIMORFISMO
separador("DEMOSTRACIÓN DE POLIMORFISMO")

for servicio in servicios:
    try:
        print(servicio.describir_servicio())
        print(
            "Costo por 2 horas:",
            servicio.calcular_costo(2)
        )

    except Exception as error:
        print("Error controlado:", error)


# RESUMEN FINAL
separador("RESUMEN FINAL DEL SISTEMA")

print("Clientes registrados:", len(clientes))
print("Servicios registrados:", len(servicios))
print("Reservas creadas:", len(reservas))

print("\nEl sistema finalizó correctamente.")
print("Revise el archivo sistema.log para consultar eventos y errores.")