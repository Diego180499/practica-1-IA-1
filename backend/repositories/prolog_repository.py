import re
from pathlib import Path

from pyswip import Prolog

from exceptions import PrologError


_repository_instance: "PrologRepository | None" = None


def get_prolog_repository() -> "PrologRepository":
    global _repository_instance
    if _repository_instance is None:
        _repository_instance = PrologRepository()
    return _repository_instance


class PrologRepository:
    """Capa de acceso a datos: comunicación directa con SWI-Prolog vía PySwip."""

    _ATOM_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")

    def __init__(self) -> None:
        self._prolog = Prolog()
        self._knowledge_path = (
            Path(__file__).resolve().parent.parent / "knowledge" / "rutas.pl"
        )
        if not self._knowledge_path.exists():
            raise PrologError(
                f"No se encontró el archivo Prolog: {self._knowledge_path}"
            )
        try:
            self._prolog.consult(str(self._knowledge_path))
        except Exception as exc:
            raise PrologError(f"Error al cargar la base de conocimiento: {exc}") from exc

    def normalizar_ciudad(self, nombre: str) -> str:
        """Convierte el nombre a átomo Prolog válido (sin implementar lógica de rutas)."""
        atomo = nombre.strip().lower().replace(" ", "_").replace("-", "_")
        if not self._ATOM_PATTERN.match(atomo):
            raise ValueError(
                "Nombre de ciudad inválido. Use solo letras, números y espacios."
            )
        return atomo

    def atomo_a_etiqueta(self, atomo: str) -> str:
        return atomo.replace("_", " ").title()

    @staticmethod
    def _prolog_a_python(valor):
        if isinstance(valor, list):
            return [PrologRepository._prolog_a_python(v) for v in valor]
        if isinstance(valor, (str, bytes)):
            return valor.decode() if isinstance(valor, bytes) else valor
        if isinstance(valor, (int, float)):
            return valor
        return str(valor)

    @staticmethod
    def _prolog_numero(valor) -> float:
        if isinstance(valor, (int, float)):
            return float(valor)
        return float(str(valor))

    def listar_ciudades(self) -> list[str]:
        try:
            resultado = list(self._prolog.query("listar_ciudades(Ciudades)"))
        except Exception as exc:
            raise PrologError(f"Error al listar ciudades: {exc}") from exc
        if not resultado:
            return []
        ciudades = self._prolog_a_python(resultado[0]["Ciudades"])
        return [self.atomo_a_etiqueta(c) for c in ciudades]

    def ciudad_existe(self, ciudad: str) -> bool:
        try:
            return bool(list(self._prolog.query(f"ciudad_existe({ciudad})")))
        except Exception as exc:
            raise PrologError(f"Error al verificar ciudad: {exc}") from exc

    def hay_rutas(self, origen: str, destino: str) -> bool:
        try:
            return bool(
                list(self._prolog.query(f"hay_rutas({origen}, {destino})"))
            )
        except Exception as exc:
            raise PrologError(f"Error al verificar rutas: {exc}") from exc

    def todas_las_rutas(self, origen: str, destino: str) -> list[dict]:
        try:
            resultado = list(
                self._prolog.query(f"todas_las_rutas({origen}, {destino}, Rutas)")
            )
        except Exception as exc:
            raise PrologError(f"Error al buscar rutas: {exc}") from exc
        if not resultado:
            return []
        rutas = self._prolog_a_python(resultado[0]["Rutas"])
        return [
            {
                "ruta": [self.atomo_a_etiqueta(c) for c in par[0]],
                "distancia": self._prolog_numero(par[1]),
            }
            for par in rutas
        ]

    def ruta_mas_corta(self, origen: str, destino: str) -> dict | None:
        try:
            resultado = list(
                self._prolog.query(
                    f"ruta_mas_corta({origen}, {destino}, Ruta, Distancia)"
                )
            )
        except Exception as exc:
            raise PrologError(f"Error al calcular ruta más corta: {exc}") from exc
        if not resultado:
            return None
        sol = resultado[0]
        ruta = self._prolog_a_python(sol["Ruta"])
        return {
            "ruta": [self.atomo_a_etiqueta(c) for c in ruta],
            "distancia": self._prolog_numero(sol["Distancia"]),
        }

    def agregar_conexion(self, origen: str, destino: str, distancia: float) -> bool:
        try:
            return bool(
                list(
                    self._prolog.query(
                        f"agregar_conexion({origen}, {destino}, {int(distancia)})"
                    )
                )
            )
        except Exception as exc:
            raise PrologError(f"Error al agregar conexión: {exc}") from exc

    def persistir_conexion_en_archivo(
        self, origen: str, destino: str, distancia: int
    ) -> None:
        hecho = f"conectado({origen}, {destino}, {distancia}).\n"
        try:
            contenido = self._knowledge_path.read_text(encoding="utf-8")
        except OSError as exc:
            raise PrologError(f"Error al leer {self._knowledge_path}: {exc}") from exc

        if hecho.strip() not in contenido:
            try:
                with self._knowledge_path.open("a", encoding="utf-8") as archivo:
                    archivo.write(hecho)
            except OSError as exc:
                raise PrologError(
                    f"Error al persistir conexión en {self._knowledge_path}: {exc}"
                ) from exc
