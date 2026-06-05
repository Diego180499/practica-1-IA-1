from exceptions import CiudadInvalidaError, CiudadYaExisteError, PrologError
from repositories.prolog_repository import PrologRepository, get_prolog_repository


class CityService:
    """Orquesta la lógica de negocio para agregar nuevas ciudades al grafo."""

    def __init__(self, repository: PrologRepository | None = None) -> None:
        self._repository = repository or get_prolog_repository()

    def agregar_ciudad(self, ciudad: str, conexiones: list[dict]) -> dict:
        try:
            ciudad_atom = self._repository.normalizar_ciudad(ciudad)
        except ValueError as exc:
            raise CiudadInvalidaError(str(exc)) from exc

        if self._repository.ciudad_existe(ciudad_atom):
            raise CiudadYaExisteError(ciudad_atom)

        if not conexiones:
            raise CiudadInvalidaError(
                "Debe proporcionar al menos una conexión para la nueva ciudad."
            )

        conexiones_agregadas: list[dict] = []
        destinos_vistos: set[str] = set()

        for conexion in conexiones:
            try:
                destino_atom = self._repository.normalizar_ciudad(conexion["destino"])
            except ValueError as exc:
                raise CiudadInvalidaError(str(exc)) from exc

            distancia = int(conexion["distancia"])

            if destino_atom == ciudad_atom:
                raise CiudadInvalidaError(
                    "La nueva ciudad no puede conectarse consigo misma."
                )

            if destino_atom in destinos_vistos:
                raise CiudadInvalidaError(
                    f"La ciudad destino '{destino_atom}' está duplicada en las conexiones."
                )
            destinos_vistos.add(destino_atom)

            if not self._repository.ciudad_existe(destino_atom):
                raise CiudadInvalidaError(
                    f"La ciudad destino '{destino_atom}' no existe."
                )

        for conexion in conexiones:
            destino_atom = self._repository.normalizar_ciudad(conexion["destino"])
            distancia = int(conexion["distancia"])

            if not self._repository.agregar_conexion(
                ciudad_atom, destino_atom, distancia
            ):
                raise PrologError(
                    f"No se pudo agregar la conexión {ciudad_atom} -> {destino_atom}."
                )

            self._repository.persistir_conexion_en_archivo(
                ciudad_atom, destino_atom, distancia
            )

            conexiones_agregadas.append(
                {
                    "origen": ciudad_atom,
                    "destino": destino_atom,
                    "distancia": distancia,
                }
            )

        total = len(conexiones_agregadas)
        return {
            "ciudad_agregada": ciudad_atom,
            "conexiones": conexiones_agregadas,
            "mensaje": (
                f"Ciudad '{ciudad_atom}' agregada exitosamente "
                f"con {total} conexión(es)."
            ),
        }
