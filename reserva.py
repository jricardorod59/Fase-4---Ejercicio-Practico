import logging

from excepciones import (
    ReservaInvalidaError,
    OperacionNoPermitidaError,
    ServicioNoDisponibleError
)


logging.basicConfig(
    filename="sistema.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Reserva:
    def __init__(self, cliente, servicio, duracion):
        if cliente is None:
            raise ReservaInvalidaError(
                "La reserva debe tener un cliente asociado."
            )

        if servicio is None:
            raise ReservaInvalidaError(
                "La reserva debe tener un servicio asociado."
            )

        if duracion <= 0:
            raise ReservaInvalidaError(
                "La duración de la reserva debe ser mayor que cero."
            )

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

        logging.info(
            f"Reserva creada para {cliente.nombre} "
            f"con servicio {servicio.nombre}."
        )

    def confirmar(self):
        try:
            self.servicio.validar_disponibilidad()

            if self.estado == "Cancelada":
                raise OperacionNoPermitidaError(
                    "No se puede confirmar una reserva cancelada."
                )

            if self.estado == "Confirmada":
                raise OperacionNoPermitidaError(
                    "La reserva ya se encuentra confirmada."
                )

        except (
            ServicioNoDisponibleError,
            OperacionNoPermitidaError
        ) as error:

            logging.error(
                f"Error al confirmar reserva: {error}"
            )

            raise

        else:
            self.estado = "Confirmada"

            logging.info(
                f"Reserva confirmada para {self.cliente.nombre}."
            )

            return "Reserva confirmada correctamente."

        finally:
            logging.info(
                "Finalizó el proceso de confirmación de reserva."
            )

    def cancelar(self):
        try:
            if self.estado == "Cancelada":
                raise OperacionNoPermitidaError(
                    "La reserva ya se encuentra cancelada."
                )

            if self.estado == "Procesada":
                raise OperacionNoPermitidaError(
                    "No se puede cancelar una reserva procesada."
                )

        except OperacionNoPermitidaError as error:

            logging.error(
                f"Error al cancelar reserva: {error}"
            )

            raise

        else:
            self.estado = "Cancelada"

            logging.info(
                f"Reserva cancelada para {self.cliente.nombre}."
            )

            return "Reserva cancelada correctamente."

        finally:
            logging.info(
                "Finalizó el proceso de cancelación."
            )

    def procesar(self, impuesto=0, descuento=0):
        try:
            if self.estado != "Confirmada":
                raise OperacionNoPermitidaError(
                    "La reserva debe estar confirmada antes de procesarse."
                )

            costo = self.servicio.calcular_costo(
                self.duracion,
                impuesto,
                descuento
            )

        except Exception as error:

            logging.error(
                f"Error durante el procesamiento de la reserva: {error}"
            )

            raise ReservaInvalidaError(
                "No fue posible procesar la reserva."
            ) from error

        else:
            self.estado = "Procesada"

            logging.info(
                f"Reserva procesada correctamente. Costo: ${costo}"
            )

            return costo

        finally:
            logging.info(
                "Finalizó el procesamiento de la reserva."
            )

    def mostrar_reserva(self):
        return (
            f"Cliente: {self.cliente.nombre} | "
            f"Servicio: {self.servicio.nombre} | "
            f"Duración: {self.duracion} horas | "
            f"Estado: {self.estado}"
        )