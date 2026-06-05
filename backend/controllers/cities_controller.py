from fastapi import APIRouter, HTTPException, status

from exceptions import CiudadInvalidaError, CiudadYaExisteError, PrologError
from models.schemas import (
    CiudadAgregadaResponse,
    CiudadInput,
    ConexionAgregadaResponse,
    ErrorResponse,
)
from services.city_service import CityService

router = APIRouter(prefix="/ciudades", tags=["Ciudades"])

_service = CityService()


@router.post(
    "",
    response_model=CiudadAgregadaResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
        503: {"model": ErrorResponse},
    },
    summary="Agregar nueva ciudad",
    description=(
        "Agrega una nueva ciudad y sus conexiones a la base de conocimiento Prolog. "
        "Los hechos se persisten en knowledge/rutas.pl."
    ),
)
def agregar_ciudad(payload: CiudadInput) -> CiudadAgregadaResponse:
    try:
        resultado = _service.agregar_ciudad(
            ciudad=payload.ciudad,
            conexiones=[c.model_dump() for c in payload.conexiones],
        )
    except CiudadYaExisteError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except CiudadInvalidaError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PrologError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500, detail=f"Error interno: {exc}"
        ) from exc

    return CiudadAgregadaResponse(
        ciudad_agregada=resultado["ciudad_agregada"],
        conexiones=[
            ConexionAgregadaResponse(**c) for c in resultado["conexiones"]
        ],
        mensaje=resultado["mensaje"],
    )
