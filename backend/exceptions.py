class PrologError(Exception):
    """Error de comunicación o ejecución con el motor Prolog."""


class CiudadNoExisteError(Exception):
    def __init__(self, ciudad: str) -> None:
        self.ciudad = ciudad
        super().__init__(f"La ciudad '{ciudad}' no existe en la base de conocimiento")


class SinRutasError(Exception):
    def __init__(self, origen: str, destino: str) -> None:
        self.origen = origen
        self.destino = destino
        super().__init__(
            f"No hay rutas disponibles entre '{origen}' y '{destino}'"
        )


class CiudadInvalidaError(Exception):
    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje)


class CiudadYaExisteError(Exception):
    def __init__(self, ciudad: str) -> None:
        self.ciudad = ciudad
        super().__init__(
            f"La ciudad '{ciudad}' ya existe en la base de conocimiento."
        )
