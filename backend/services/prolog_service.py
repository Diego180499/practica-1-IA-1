from exceptions import (
    CiudadInvalidaError,
    CiudadNoExisteError,
    SinRutasError,
)
from repositories.prolog_repository import PrologRepository, get_prolog_repository


class PrologService:
    """Orquesta las operaciones: valida entradas y delega consultas al repositorio."""

    def __init__(self, repository: PrologRepository | None = None) -> None:
        self._repository = repository or get_prolog_repository()

    def _resolver_atomos(self, origen: str, destino: str) -> tuple[str, str]:
        try:
            origen_atom = self._repository.normalizar_ciudad(origen)
            destino_atom = self._repository.normalizar_ciudad(destino)
        except ValueError as exc:
            raise CiudadInvalidaError(str(exc)) from exc
        return origen_atom, destino_atom

    def _validar_ciudades_existen(self, origen_atom: str, destino_atom: str) -> None:
        if not self._repository.ciudad_existe(origen_atom):
            raise CiudadNoExisteError(
                self._repository.atomo_a_etiqueta(origen_atom)
            )
        if not self._repository.ciudad_existe(destino_atom):
            raise CiudadNoExisteError(
                self._repository.atomo_a_etiqueta(destino_atom)
            )

    def listar_ciudades(self) -> list[str]:
        return self._repository.listar_ciudades()

    def buscar_rutas(self, origen: str, destino: str) -> dict:
        origen_atom, destino_atom = self._resolver_atomos(origen, destino)
        self._validar_ciudades_existen(origen_atom, destino_atom)

        rutas = self._repository.todas_las_rutas(origen_atom, destino_atom)
        if not rutas:
            raise SinRutasError(
                self._repository.atomo_a_etiqueta(origen_atom),
                self._repository.atomo_a_etiqueta(destino_atom),
            )
        rutas.sort(key=lambda r: r["distancia"])
        return {
            "origen": self._repository.atomo_a_etiqueta(origen_atom),
            "destino": self._repository.atomo_a_etiqueta(destino_atom),
            "rutas": rutas,
        }

    def ruta_mas_corta(self, origen: str, destino: str) -> dict:
        origen_atom, destino_atom = self._resolver_atomos(origen, destino)
        self._validar_ciudades_existen(origen_atom, destino_atom)

        ruta = self._repository.ruta_mas_corta(origen_atom, destino_atom)
        if ruta is None:
            raise SinRutasError(
                self._repository.atomo_a_etiqueta(origen_atom),
                self._repository.atomo_a_etiqueta(destino_atom),
            )
        return {
            "origen": self._repository.atomo_a_etiqueta(origen_atom),
            "destino": self._repository.atomo_a_etiqueta(destino_atom),
            **ruta,
        }

    def agregar_conexion(self, origen: str, destino: str, distancia: float) -> dict:
        try:
            origen_atom = self._repository.normalizar_ciudad(origen)
            destino_atom = self._repository.normalizar_ciudad(destino)
        except ValueError as exc:
            raise CiudadInvalidaError(str(exc)) from exc

        if origen_atom == destino_atom:
            raise CiudadInvalidaError("Origen y destino no pueden ser la misma ciudad")

        if not self._repository.agregar_conexion(origen_atom, destino_atom, distancia):
            raise CiudadInvalidaError(
                "No se pudo agregar la conexión. Verifique los datos enviados."
            )

        return {
            "origen": self._repository.atomo_a_etiqueta(origen_atom),
            "destino": self._repository.atomo_a_etiqueta(destino_atom),
            "distancia": distancia,
        }
