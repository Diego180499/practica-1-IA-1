from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from controllers.cities_controller import router as cities_router
from controllers.routes_controller import router

app = FastAPI(
    title="Rutas Interdepartamentales Guatemala",
    description=(
        "API REST para consultar rutas óptimas entre ciudades. "
        "La lógica de búsqueda reside en Prolog (SWI-Prolog); "
        "Python actúa únicamente como puente hacia el frontend."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(cities_router)


@app.get("/health", tags=["Sistema"])
def health() -> dict:
    return {"estado": "ok", "motor": "prolog"}
