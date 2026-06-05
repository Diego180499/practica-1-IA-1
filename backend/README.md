# Backend — Rutas interdepartamentales

API REST con **FastAPI** que delega toda la lógica de rutas a **SWI-Prolog** mediante **PySwip**.

## Arquitectura (Repository Pattern)

| Capa | Responsabilidad |
|------|-----------------|
| `controllers/` | Endpoints HTTP |
| `services/` | Validación y orquestación (sin lógica de grafos) |
| `repositories/` | Consultas PySwip a Prolog |
| `knowledge/rutas.pl` | Hechos, reglas, búsqueda y ruta mínima |

## Requisitos previos

1. **Python 3.10+**
2. **SWI-Prolog** instalado y en el `PATH`  
   - Windows: [https://www.swi-prolog.org/download/stable](https://www.swi-prolog.org/download/stable)

## Instalación

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Documentación interactiva: [http://localhost:8000/docs](http://localhost:8000/docs)

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/ciudades` | Lista ciudades del grafo |
| POST | `/rutas` | Todas las rutas entre origen y destino |
| POST | `/ruta-corta` | Ruta con menor distancia |
| POST | `/ciudad` | Agrega conexión entre ciudades existentes (memoria) |
| POST | `/ciudades` | Agrega nueva ciudad con conexiones (memoria + archivo `.pl`) |
| GET | `/health` | Estado del servicio |

### Ejemplo: ruta más corta

```json
POST /ruta-corta
{
  "origen": "Guatemala",
  "destino": "Flores"
}
```

### Ejemplo: agregar nueva ciudad

```json
POST /ciudades
{
  "ciudad": "Jalapa",
  "conexiones": [
    { "destino": "Guatemala", "distancia": 185 },
    { "destino": "Chiquimula", "distancia": 120 }
  ]
}
```

### Ejemplo: agregar conexión

```json
POST /ciudad
{
  "origen": "Retalhuleu",
  "destino": "Mazatenango",
  "distancia": 45
}
```

Los nombres se normalizan a átomos Prolog (`Puerto Barrios` → `puerto_barrios`).

## Notas

- Las conexiones agregadas con `POST /ciudad` persisten solo en la sesión actual de Prolog.
- Reiniciar el servidor restaura únicamente los hechos definidos en `knowledge/rutas.pl`.
