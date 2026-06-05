from pydantic import BaseModel, Field, field_validator


class BusquedaRutaRequest(BaseModel):
    origen: str = Field(..., min_length=1, description="Ciudad de origen")
    destino: str = Field(..., min_length=1, description="Ciudad de destino")

    @field_validator("origen", "destino")
    @classmethod
    def no_vacio(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("El nombre de la ciudad no puede estar vacío")
        return valor.strip()


class AgregarConexionRequest(BaseModel):
    origen: str = Field(..., min_length=1)
    destino: str = Field(..., min_length=1)
    distancia: float = Field(..., gt=0, description="Distancia en kilómetros")

    @field_validator("origen", "destino")
    @classmethod
    def no_vacio(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("El nombre de la ciudad no puede estar vacío")
        return valor.strip()


class RutaResponse(BaseModel):
    ruta: list[str]
    distancia: float


class RutasListResponse(BaseModel):
    origen: str
    destino: str
    rutas: list[RutaResponse]
    total: int


class RutaCortaResponse(BaseModel):
    origen: str
    destino: str
    ruta: list[str]
    distancia: float
    es_ruta_minima: bool = True


class CiudadesResponse(BaseModel):
    ciudades: list[str]
    total: int


class ConexionCreadaResponse(BaseModel):
    mensaje: str
    origen: str
    destino: str
    distancia: float


class ErrorResponse(BaseModel):
    detalle: str


class ConexionInput(BaseModel):
    destino: str = Field(..., min_length=2, description="Ciudad destino")
    distancia: int = Field(..., gt=0, description="Distancia en kilómetros")

    @field_validator("destino")
    @classmethod
    def destino_valido(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("El nombre de la ciudad destino no puede estar vacío")
        return valor.strip()


class CiudadInput(BaseModel):
    ciudad: str = Field(..., min_length=2, description="Nombre de la nueva ciudad")
    conexiones: list[ConexionInput] = Field(
        ...,
        min_length=1,
        description="Conexiones hacia ciudades existentes",
    )

    @field_validator("ciudad")
    @classmethod
    def ciudad_valida(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("El nombre de la ciudad no puede estar vacío.")
        return valor.strip()


class ConexionAgregadaResponse(BaseModel):
    origen: str
    destino: str
    distancia: int


class CiudadAgregadaResponse(BaseModel):
    ciudad_agregada: str
    conexiones: list[ConexionAgregadaResponse]
    mensaje: str
