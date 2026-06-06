# Arquitectura del Proyecto – Rutas Guatemala
**Práctica 1 – Inteligencia Artificial | 2026**

---

## Arquitectura General: Cliente – Servidor

El proyecto sigue una arquitectura **Cliente – Servidor** de dos capas, donde el frontend actúa como cliente y el backend como servidor. La comunicación entre ambos ocurre exclusivamente mediante una **API REST sobre HTTP**.

```
┌─────────────────────────────────────────────────────────────────────┐
│                          CLIENTE (Frontend)                         │
│                     Navegador Web – Vanilla JS                      │
│                                                                     │
│   index.html ──► css/styles.css                                     │
│                                                                     │
│   js/api.js         →  Fetch API (HTTP requests)                    │
│   js/ui.js          →  Renderizado del DOM                          │
│   js/app.js         →  Orquestador / Event Listeners                │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                    HTTP / REST JSON
                    localhost:8000
                             │
┌────────────────────────────▼────────────────────────────────────────┐
│                        SERVIDOR (Backend)                           │
│                      Python – FastAPI + Uvicorn                     │
│                                                                     │
│  controllers/   →  Reciben requests HTTP, retornan respuestas       │
│  services/      →  Lógica de negocio y validaciones                 │
│  repositories/  →  Comunicación con SWI-Prolog vía PySwip           │
│  models/        →  Schemas Pydantic (validación de datos)           │
│                                                                     │
│                    ┌──────────────────────┐                         │
│                    │   Motor de Inferencia│                         │
│                    │     SWI-Prolog       │                         │
│                    │  knowledge/rutas.pl  │                         │
│                    └──────────────────────┘                         │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Flujo de una petición

```
Usuario interactúa con la UI
        │
        ▼
app.js captura el evento
        │
        ▼
api.js ejecuta fetch() → POST/GET http://localhost:8000/<endpoint>
        │
        ▼
FastAPI recibe el request → Controller valida con Pydantic
        │
        ▼
Service aplica reglas de negocio
        │
        ▼
Repository consulta SWI-Prolog vía PySwip
        │
        ▼
rutas.pl ejecuta la lógica (búsqueda de rutas, ruta más corta, etc.)
        │
        ▼
Resultado sube por las capas → JSON response
        │
        ▼
api.js recibe el JSON → ui.js renderiza en el DOM
```

---

## Responsabilidades por capa

| Capa | Tecnología | Responsabilidad |
|---|---|---|
| **Vista** | HTML5 + CSS3 | Estructura y estilos de la interfaz |
| **Cliente** | JavaScript (ES6+) | Consumo de la API, manipulación del DOM |
| **Controladores** | FastAPI (Python) | Enrutamiento HTTP, serialización de respuestas |
| **Servicios** | Python | Validaciones de dominio y lógica de negocio |
| **Repositorio** | Python + PySwip | Puente entre Python y SWI-Prolog |
| **Motor lógico** | SWI-Prolog | Base de conocimiento, búsqueda de rutas |
| **Persistencia** | Archivo `.pl` | Almacenamiento de hechos (ciudades y conexiones) |

---

## Endpoints de la API REST

| Método | Endpoint | Función |
|---|---|---|
| `GET` | `/health` | Verificar que el servidor está activo |
| `GET` | `/ciudades` | Listar todas las ciudades disponibles |
| `POST` | `/rutas` | Buscar todas las rutas entre dos ciudades |
| `POST` | `/ruta-corta` | Obtener la ruta de menor distancia |
| `POST` | `/ciudades` | Agregar una nueva ciudad con conexiones |
| `POST` | `/ciudad` | Agregar una nueva conexión entre ciudades |

---

## Persistencia

No se utiliza base de datos relacional. El almacenamiento es el propio archivo **`knowledge/rutas.pl`**:

- Los **hechos iniciales** (`conectado/3`) están escritos directamente en el archivo.
- Las **nuevas conexiones** agregadas en tiempo de ejecución se persisten mediante `assertz` en memoria y escritura directa al archivo `.pl`, garantizando que sobrevivan reinicios del servidor.

---

*Documento generado el 06 de junio de 2026.*
