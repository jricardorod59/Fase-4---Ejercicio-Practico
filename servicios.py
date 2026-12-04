from abc import ABC, abstractmethod
from excepciones import (
    ServicioInvalidoError,
    ServicioNoDisponibleError,
    CalculoCostoError
)


class Servicio(ABC):
    def __init__(self, codigo, nombre, precio_base, disponible=True):
        if not codigo:
            raise ServicioInvalidoError(
                "El código del servicio es obligatorio."
            )

        if not nombre:
            raise ServicioInvalidoError(
                "El nombre del servicio es obligatorio."
            )

        if precio_base <= 0:
            raise ServicioInvalidoError(
                "El precio base debe ser mayor que cero."
            )

        self._codigo = codigo
        self._nombre = nombre
        self._precio_base = precio_base
        self._disponible = disponible

    @property
    def codigo(self):
        return self._codigo

    @property
    def nombre(self):
        return self._nombre

    @property
    def precio_base(self):
        return self._precio_base

    @property
    def disponible(self):
        return self._disponible

    def cambiar_disponibilidad(self, estado):
        self._disponible = bool(estado)

    def validar_disponibilidad(self):
        if not self._disponible:
            raise ServicioNoDisponibleError(
                f"El servicio {self._nombre} no está disponible."
            )

    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass


class ReservaSala(Servicio):
    def __init__(
        self,
        codigo,
        nombre,
        precio_base,
        capacidad,
        disponible=True
    ):
        super().__init__(codigo, nombre, precio_base, disponible)

        if capacidad <= 0:
            raise ServicioInvalidoError(
                "La capacidad de la sala debe ser mayor que cero."
            )

        self.capacidad = capacidad

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        try:
            if duracion <= 0:
                raise CalculoCostoError(
                    "La duración debe ser mayor que cero."
                )

            subtotal = self._precio_base * duracion
            subtotal -= subtotal * descuento / 100
            total = subtotal + subtotal * impuesto / 100

            return round(total, 2)

        except TypeError as error:
            raise CalculoCostoError(
                "Los valores utilizados en el cálculo no son válidos."
            ) from error

    def describir_servicio(self):
        return (
            f"Sala: {self._nombre} | "
            f"Capacidad: {self.capacidad} personas | "
            f"Precio por hora: ${self._precio_base}"
        )


class AlquilerEquipo(Servicio):
    def __init__(
        self,
        codigo,
        nombre,
        precio_base,
        tipo_equipo,
        disponible=True
    ):
        super().__init__(codigo, nombre, precio_base, disponible)

        if not tipo_equipo:
            raise ServicioInvalidoError(
                "Debe indicar el tipo de equipo."
            )

        self.tipo_equipo = tipo_equipo

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        try:
            if duracion <= 0:
                raise CalculoCostoError(
                    "La duración debe ser mayor que cero."
                )

            subtotal = self._precio_base * duracion
            subtotal -= subtotal * descuento / 100
            total = subtotal + subtotal * impuesto / 100

            return round(total, 2)

        except TypeError as error:
            raise CalculoCostoError(
                "Error en los datos utilizados para calcular el costo."
            ) from error

    def describir_servicio(self):
        return (
            f"Equipo: {self._nombre} | "
            f"Tipo: {self.tipo_equipo} | "
            f"Precio por hora: ${self._precio_base}"
        )


class AsesoriaEspecializada(Servicio):
    def __init__(
        self,
        codigo,
        nombre,
        precio_base,
        especialidad,
        disponible=True
    ):
        super().__init__(codigo, nombre, precio_base, disponible)

        if not especialidad:
            raise ServicioInvalidoError(
                "La especialidad es obligatoria."
            )

        self.especialidad = especialidad

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        try:
            if duracion <= 0:
                raise CalculoCostoError(
                    "La duración debe ser mayor que cero."
                )

            subtotal = self._precio_base * duracion
            subtotal -= subtotal * descuento / 100
            total = subtotal + subtotal * impuesto / 100

            return round(total, 2)

        except TypeError as error:
            raise CalculoCostoError(
                "No fue posible calcular el costo de la asesoría."
            ) from error

    def describir_servicio(self):
        return (
            f"Asesoría: {self._nombre} | "
            f"Especialidad: {self.especialidad} | "
            f"Precio por hora: ${self._precio_base}"
        )