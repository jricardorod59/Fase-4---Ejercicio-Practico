class ErrorSistema(Exception):
    """Excepción base del sistema Software FJ."""
    pass


class ClienteInvalidoError(ErrorSistema):
    pass


class ServicioInvalidoError(ErrorSistema):
    pass


class ServicioNoDisponibleError(ErrorSistema):
    pass


class ReservaInvalidaError(ErrorSistema):
    pass


class OperacionNoPermitidaError(ErrorSistema):
    pass


class CalculoCostoError(ErrorSistema):
    pass