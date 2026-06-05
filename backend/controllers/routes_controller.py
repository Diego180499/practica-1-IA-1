from fastapi import APIRouter, HTTPException

from exceptions import (
    CiudadInvalidaError,
    CiudadNoExisteError,
    PrologError,
    SinRutasError,
)
from models.schemas import (
    AgregarConexionRequest,
    BusquedaRutaRequest,
    CiudadesResponse,
    ConexionCreadaResponse,
    ErrorResponse,
    RutaCortaResponse,
    RutaResponse,
    RutasListResponse,
)
from services.prolog_service import PrologService

router = APIRouter(tags=["Rutas Interdepartamentales"])

_service = PrologService()


@router.get(
    "/ciudades",
    response_model=CiudadesResponse,
    responses={503: {"model": ErrorResponse}},
    summary="Listar ciudades disponibles",
)
def listar_ciudades() -> CiudadesResponse:
    try:
        ciudades = _service.listar_ciudades()
    except PrologError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return CiudadesResponse(ciudades=ciudades, total=len(ciudades))


@router.post(
    "/rutas",
    response_model=RutasListResponse,
    responses={
        404: {"model": ErrorResponse},
        400: {"model": ErrorResponse},
        503: {"model": ErrorResponse},
    },
    summary="Buscar todas las rutas entre dos ciudades",
)
def buscar_rutas(peticion: BusquedaRutaRequest) -> RutasListResponse:
    try:
        resultado = _service.buscar_rutas(peticion.origen, peticion.destino)
    except CiudadInvalidaError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except CiudadNoExisteError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except SinRutasError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except PrologError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    rutas = resultado["rutas"]
    return RutasListResponse(
        origen=resultado["origen"],
        destino=resultado["destino"],
        rutas=[RutaResponse(**r) for r in rutas],
        total=len(rutas),
    )


@router.post(
    "/ruta-corta",
    response_model=RutaCortaResponse,
    responses={
        404: {"model": ErrorResponse},
        400: {"model": ErrorResponse},
        503: {"model": ErrorResponse},
    },
    summary="Obtener la ruta más corta entre dos ciudades",
)
def ruta_mas_corta(peticion: BusquedaRutaRequest) -> RutaCortaResponse:
    try:
        resultado = _service.ruta_mas_corta(peticion.origen, peticion.destino)
    except CiudadInvalidaError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except CiudadNoExisteError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except SinRutasError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except PrologError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    return RutaCortaResponse(
        origen=resultado["origen"],
        destino=resultado["destino"],
        ruta=resultado["ruta"],
        distancia=resultado["distancia"],
    )


@router.post(
    "/ciudad",
    response_model=ConexionCreadaResponse,
    responses={
        400: {"model": ErrorResponse},
        503: {"model": ErrorResponse},
    },
    summary="Agregar nueva conexión entre ciudades",
)
def agregar_conexion(peticion: AgregarConexionRequest) -> ConexionCreadaResponse:
    try:
        resultado = _service.agregar_conexion(
            peticion.origen, peticion.destino, peticion.distancia
        )
    except CiudadInvalidaError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PrologError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    return ConexionCreadaResponse(
        mensaje="Conexión agregada correctamente",
        origen=resultado["origen"],
        destino=resultado["destino"],
        distancia=resultado["distancia"],
    )
