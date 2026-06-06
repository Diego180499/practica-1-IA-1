# Manual Técnico – Rutas Guatemala
### Sistema de Rutas Interdepartamentales
**Práctica 1 – Inteligencia Artificial | 2026**

---

## Tabla de Contenidos

1. [Documentación Técnica – Frontend](#1-documentación-técnica--frontend)
   - [1.1 Tecnologías usadas](#11-tecnologías-usadas)
   - [1.2 Patrón de diseño](#12-patrón-de-diseño)
   - [1.3 Responsabilidad de cada vista / sección](#13-responsabilidad-de-cada-vista--sección)
   - [1.4 Distribución de carpetas](#14-distribución-de-carpetas)
   - [1.5 Consumo de la API REST](#15-consumo-de-la-api-rest)
   - [1.6 Paleta de colores](#16-paleta-de-colores)
   - [1.7 Consideraciones adicionales](#17-consideraciones-adicionales)

2. [Documentación Técnica – Backend](#2-documentación-técnica--backend)
   - [2.1 Tecnologías usadas](#21-tecnologías-usadas)
   - [2.2 Patrón de diseño](#22-patrón-de-diseño)
   - [2.3 Detalle de endpoints](#23-detalle-de-endpoints)
   - [2.4 Distribución de carpetas](#24-distribución-de-carpetas)
   - [2.5 Hechos y reglas Prolog](#25-hechos-y-reglas-prolog)
   - [2.6 Responsabilidades de Prolog](#26-responsabilidades-de-prolog)
   - [2.7 Responsabilidades de Python](#27-responsabilidades-de-python)
   - [2.8 Pasos para iniciar la aplicación](#28-pasos-para-iniciar-la-aplicación)

---

---

# 1. Documentación Técnica – Frontend

## 1.1 Tecnologías usadas

| Tecnología | Versión | Uso |
|---|---|---|
| **HTML5** | — | Estructura y semántica de la interfaz |
| **CSS3** | — | Estilos, variables CSS, responsive design |
| **JavaScript (ES6+)** | Vanilla | Lógica de interacción, manipulación del DOM |
| **Fetch API** | Nativa del navegador | Consumo de la API REST del backend |

No se utiliza ningún framework ni librería de terceros (sin React, Vue, Angular, jQuery, etc.). El frontend es completamente vanilla, lo que garantiza cero dependencias externas y carga instantánea.

---

## 1.2 Patrón de diseño

El frontend implementa el patrón **Separación de Responsabilidades (Separation of Concerns)** combinado con el **Módulo Pattern** de JavaScript. La aplicación divide toda su lógica en tres módulos JavaScript independientes que se cargan secuencialmente:

```
api.js  →  ui.js  →  app.js
```

- **`api.js`** actúa como la capa de **acceso a datos**: encapsula toda comunicación HTTP con el backend. Ningún otro módulo realiza llamadas `fetch` directamente.
- **`ui.js`** actúa como la capa de **presentación / vista**: contiene todas las funciones que leen o escriben en el DOM, sin conocer la lógica de negocio ni el detalle de las peticiones HTTP.
- **`app.js`** actúa como el **controlador / orquestador**: inicializa la aplicación, registra los event listeners y coordina las llamadas entre `api.js` y `ui.js`.

Este patrón es análogo al MVC aplicado al frontend sin framework: Model (api.js), View (ui.js), Controller (app.js).

---

## 1.3 Responsabilidad de cada vista / sección

La aplicación es una **SPA de una sola página** (`index.html`). Las secciones funcionales son:

### Header (`<header>`)
Muestra el nombre de la aplicación y el indicador de estado del backend en tiempo real. El punto verde/rojo y la etiqueta "Conectado / Desconectado" se actualizan al inicio y después de cada operación fallida.

### Banner de error de backend (`#bannerBackend`)
Barra roja visible en la parte superior cuando el frontend no puede alcanzar el servidor. Se oculta automáticamente cuando el backend responde con éxito.

### Panel de búsqueda (`.panel-busqueda`)
Permite al usuario seleccionar ciudad de origen y ciudad de destino desde listas desplegables. Contiene tres acciones:
- **Ver todas las rutas**: consulta y tabula todas las rutas posibles entre los dos puntos seleccionados, ordenadas de menor a mayor distancia.
- **Ruta más corta**: consulta y muestra únicamente la ruta óptima con su distancia total.
- **Limpiar**: resetea la selección y vacía el panel de resultados.

Incluye validación de UI que deshabilita los botones de búsqueda si origen y destino son iguales.

### Panel de resultados (`.panel-resultados`)
Área dinámica que puede mostrar tres estados:
1. **Placeholder**: mensaje informativo cuando aún no se ha realizado ninguna búsqueda.
2. **Spinner de carga**: animación CSS mientras se espera la respuesta del backend.
3. **Resultado exitoso**: tarjeta de ruta recomendada (modo ruta corta) o tabla con todas las rutas (modo todas las rutas). La ruta de menor distancia se resalta visualmente en la tabla.
4. **Mensaje de error**: caja roja con descripción del error en lenguaje amigable.

### Acordeón "Agregar nueva ciudad" (`#accordionCiudad`)
Formulario colapsable que permite registrar una ciudad nueva en la base de conocimiento. El usuario ingresa el nombre de la ciudad y define una o más conexiones hacia ciudades existentes (con su distancia en km). Las filas de conexión son dinámicas: se pueden agregar y eliminar en tiempo real.

### Acordeón "Conectar ciudades existentes" (`#accordionConexion`)
Formulario colapsable para crear una nueva conexión bidireccional entre dos ciudades ya registradas. Requiere origen, destino y distancia.

### Toast de notificaciones (`#toast`)
Notificación flotante en la esquina inferior derecha que aparece brevemente tras operaciones de escritura (agregar ciudad o conexión), indicando éxito (verde) o error (rojo). Se oculta automáticamente a los 3 segundos.

### Footer (`<footer>`)
Pie de página con información de la práctica.

---

## 1.4 Distribución de carpetas

```
frontend/
├── index.html          # Única página HTML de la aplicación (SPA)
├── css/
│   └── styles.css      # Hoja de estilos principal con variables CSS y responsive
└── js/
    ├── api.js          # Capa de comunicación con el backend (Fetch API)
    ├── ui.js           # Capa de renderizado y manipulación del DOM
    └── app.js          # Orquestador: inicialización y event listeners
```

---

## 1.5 Consumo de la API REST

El frontend consume la API REST del backend utilizando la **Fetch API nativa del navegador** (sin librerías externas como Axios).

Toda la comunicación está centralizada en `api.js` a través de la función genérica `apiRequest`:

```javascript
const BASE_URL = "http://localhost:8000";

async function apiRequest(endpoint, options = {}) {
  const response = await fetch(`${BASE_URL}${endpoint}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  // manejo de errores y retorno de JSON
}
```

**Características del módulo `api.js`:**

- La URL base (`http://localhost:8000`) está centralizada en una constante para facilitar su cambio en distintos entornos.
- Todas las peticiones envían y esperan recibir `Content-Type: application/json`.
- Los errores HTTP (4xx, 5xx) son capturados y relanzados como objetos `Error` con la propiedad `status` incluida, permitiendo a `ui.js` renderizar mensajes amigables según el código de estado.
- Una red no disponible lanza un `Error` con el mensaje "No se puede conectar al servidor."

**Funciones expuestas por `api.js`:**

| Función | Método | Endpoint | Descripción |
|---|---|---|---|
| `checkHealth()` | GET | `/health` | Verifica disponibilidad del backend |
| `getCiudades()` | GET | `/ciudades` | Obtiene lista de ciudades disponibles |
| `buscarRutas(origen, destino)` | POST | `/rutas` | Busca todas las rutas posibles |
| `rutaCorta(origen, destino)` | POST | `/ruta-corta` | Obtiene la ruta más corta |
| `agregarCiudad(ciudad, conexiones)` | POST | `/ciudades` | Agrega una nueva ciudad |
| `agregarConexion(origen, destino, distancia)` | POST | `/ciudad` | Agrega una nueva conexión |

---

## 1.6 Paleta de colores

La paleta está definida mediante **CSS Custom Properties (variables CSS)** en el selector `:root` de `styles.css`, lo que permite cambios globales desde un solo lugar.

| Variable CSS | Valor hex | Uso principal |
|---|---|---|
| `--color-dark-navy` | `#162447` | Header, footer, hover de acordeón |
| `--color-medium-navy` | `#1F4068` | Encabezados de tabla, header de acordeón |
| `--color-blue` | `#4A7CB5` | Botones primarios, bordes de inputs activos |
| `--color-light-blue` | `#A8C4E0` | Subtítulos, bordes de inputs, separadores |
| `--color-bg` | `#F0F4F8` | Fondo general de la página |
| `--color-white` | `#FFFFFF` | Fondo de cards y formularios |
| `--color-text-dark` | `#1A1A2E` | Texto principal |
| `--color-text-muted` | `#6B8CAE` | Texto secundario, labels, placeholder |
| `--color-success` | `#2ECC71` | Indicador de backend online, botones de guardar, toast de éxito |
| `--color-error` | `#E74C3C` | Indicador de backend offline, banner de error, toast de error |
| `--color-success-bg` | `#D4EDDA` | Fondo de la tarjeta de ruta recomendada, fila mínima en tabla |
| `--color-error-bg` | `#FDECEA` | Fondo de cajas de error |
| `--color-row-alt` | `#EDF2F7` | Filas pares de la tabla de rutas |

La identidad visual está basada en una paleta de **azules navales institucionales** que transmite confiabilidad y claridad para un sistema de consulta geográfica.

---

## 1.7 Consideraciones adicionales

**Accesibilidad (a11y):** Los elementos interactivos incluyen atributos `aria-label`, `aria-expanded`, `role="alert"` y `aria-live="polite"` para compatibilidad con lectores de pantalla.

**Responsive design:** La interfaz es adaptable mediante media queries. En pantallas menores a 600px los formularios y botones se apilan verticalmente, y el toast ocupa el ancho completo.

**Validaciones del lado cliente:** `app.js` valida que origen y destino sean distintos antes de enviar peticiones al backend, evitando llamadas innecesarias. El formulario de ciudad normaliza el nombre a minúsculas con guiones bajos (`snake_case`) para compatibilidad con los átomos Prolog del backend.

**Manejo de errores amigable:** La función `mensajeErrorAmigable` en `ui.js` traduce los códigos HTTP (400, 404, 503) a mensajes en español comprensibles para el usuario final.

---

---

# 2. Documentación Técnica – Backend

## 2.1 Tecnologías usadas

| Tecnología | Versión mínima | Rol |
|---|---|---|
| **Python** | 3.11+ | Lenguaje principal del servidor |
| **FastAPI** | ≥ 0.110.0 | Framework web para construir la API REST |
| **Pydantic** | ≥ 2.6.0 | Validación y serialización de datos (schemas) |
| **Uvicorn** | ≥ 0.27.0 | Servidor ASGI para correr FastAPI |
| **PySwip** | ≥ 0.3.0 | Puente Python ↔ SWI-Prolog (vía interfaz FFI) |
| **SWI-Prolog** | ≥ 8.x | Motor lógico para la base de conocimiento y búsqueda de rutas |

---

## 2.2 Patrón de diseño

El backend implementa una **Arquitectura en Capas (Layered Architecture)** con cuatro capas bien diferenciadas, inspirada en el patrón **MVC + Repository + Service**:

```
HTTP Request
     │
     ▼
┌─────────────────────────┐
│  CONTROLLER (FastAPI)   │  ← Recibe el request, valida con Pydantic, delega
│  routes_controller.py   │
│  cities_controller.py   │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│       SERVICE           │  ← Lógica de negocio, validaciones de dominio
│  prolog_service.py      │
│  city_service.py        │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│      REPOSITORY         │  ← Acceso a datos: comunicación directa con Prolog
│  prolog_repository.py   │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│    BASE DE CONOCIMIENTO │  ← Motor de inferencia lógica
│    knowledge/rutas.pl   │
└─────────────────────────┘
```

**¿Por qué este patrón?**

Se eligió la arquitectura en capas por las siguientes razones:

1. **Separación de responsabilidades**: Cada capa tiene una única razón para cambiar. El controlador solo conoce el protocolo HTTP; el servicio solo conoce las reglas de negocio; el repositorio solo conoce cómo hablar con Prolog.

2. **Testabilidad**: Al inyectar el repositorio en los servicios (`PrologService(repository=...)`) se pueden reemplazar las dependencias con mocks sin levantar SWI-Prolog.

3. **Claridad ante la dualidad Python/Prolog**: La arquitectura deja explícito que Python actúa como puente (bridge) hacia Prolog. La capa de repositorio encapsula toda la complejidad de la interfaz PySwip y la conversión de tipos Prolog → Python.

4. **Escalabilidad**: Agregar un nuevo motor de búsqueda (por ejemplo, un algoritmo en Python puro) implicaría solo crear un repositorio alternativo, sin tocar controladores ni servicios.

---

## 2.3 Detalle de endpoints

La API base se ejecuta en `http://localhost:8000`. Todos los endpoints devuelven y consumen JSON.

---

### `GET /health`

**Responsabilidad:** Verificar que el servidor backend está en línea y el motor Prolog fue cargado correctamente. Utilizado por el frontend para actualizar el indicador de estado.

**Request Body:** ninguno

**Query / Path Params:** ninguno

**Response Body (200 OK):**
```json
{
  "estado": "ok",
  "motor": "prolog"
}
```

---

### `GET /ciudades`

**Responsabilidad:** Listar todas las ciudades disponibles en la base de conocimiento Prolog. El frontend usa esta lista para poblar los selectores de origen y destino.

**Request Body:** ninguno

**Query / Path Params:** ninguno

**Response Body (200 OK):**
```json
{
  "ciudades": ["Guatemala", "Antigua", "Chimaltenango", "Escuintla", "..."],
  "total": 11
}
```

**Response Body (503 Service Unavailable):**
```json
{
  "detail": "Error al listar ciudades: <descripción del error Prolog>"
}
```

---

### `POST /rutas`

**Responsabilidad:** Buscar y retornar todas las rutas posibles entre una ciudad de origen y una ciudad de destino, ordenadas de menor a mayor distancia. Utiliza backtracking exhaustivo en Prolog para enumerar todos los caminos sin ciclos.

**Request Body:**
```json
{
  "origen": "guatemala",
  "destino": "quetzaltenango"
}
```

**Response Body (200 OK):**
```json
{
  "origen": "Guatemala",
  "destino": "Quetzaltenango",
  "rutas": [
    {
      "ruta": ["Guatemala", "Chimaltenango", "Solola", "Quetzaltenango"],
      "distancia": 180.0
    },
    {
      "ruta": ["Guatemala", "Antigua", "Chimaltenango", "Solola", "Quetzaltenango"],
      "distancia": 195.0
    }
  ],
  "total": 2
}
```

**Response Body (400 Bad Request):** origen y destino son iguales o nombre de ciudad inválido.

**Response Body (404 Not Found):** ciudad no existe en la base de conocimiento, o no existe ninguna ruta entre los puntos indicados.

**Response Body (503 Service Unavailable):** error de comunicación con el motor Prolog.

---

### `POST /ruta-corta`

**Responsabilidad:** Calcular y retornar únicamente la ruta de menor distancia total entre dos ciudades. Internamente ejecuta `ruta_mas_corta/4` en Prolog, que ordena todos los caminos por distancia y retorna el primero.

**Request Body:**
```json
{
  "origen": "guatemala",
  "destino": "quetzaltenango"
}
```

**Response Body (200 OK):**
```json
{
  "origen": "Guatemala",
  "destino": "Quetzaltenango",
  "ruta": ["Guatemala", "Chimaltenango", "Solola", "Quetzaltenango"],
  "distancia": 180.0,
  "es_ruta_minima": true
}
```

**Response Body (400):** mismos casos que `/rutas`.

**Response Body (404):** mismos casos que `/rutas`.

**Response Body (503):** error con el motor Prolog.

---

### `POST /ciudad`

**Responsabilidad:** Agregar una nueva conexión bidireccional entre dos ciudades ya existentes en la base de conocimiento. El hecho se persiste en `knowledge/rutas.pl` mediante `assertz` y escritura directa al archivo.

**Request Body:**
```json
{
  "origen": "guatemala",
  "destino": "jalapa",
  "distancia": 185
}
```

**Response Body (201 Created):**
```json
{
  "mensaje": "Conexión agregada correctamente",
  "origen": "Guatemala",
  "destino": "Jalapa",
  "distancia": 185.0
}
```

**Response Body (400 Bad Request):** nombre de ciudad inválido, origen igual a destino.

**Response Body (503 Service Unavailable):** error con el motor Prolog.

---

### `POST /ciudades`

**Responsabilidad:** Agregar una ciudad completamente nueva a la base de conocimiento junto con sus conexiones iniciales hacia ciudades ya existentes. Valida que la ciudad no exista previamente, que los destinos de conexión existan y que no haya destinos duplicados. Persiste cada conexión en `knowledge/rutas.pl`.

**Request Body:**
```json
{
  "ciudad": "zacapa",
  "conexiones": [
    { "destino": "chiquimula", "distancia": 45 },
    { "destino": "jalapa", "distancia": 110 }
  ]
}
```

**Response Body (201 Created):**
```json
{
  "ciudad_agregada": "zacapa",
  "conexiones": [
    { "origen": "zacapa", "destino": "chiquimula", "distancia": 45 },
    { "origen": "zacapa", "destino": "jalapa", "distancia": 110 }
  ],
  "mensaje": "Ciudad 'zacapa' agregada exitosamente con 2 conexión(es)."
}
```

**Response Body (400 Bad Request):** ciudad ya existe, nombre inválido, ciudad destino no existe, conexiones duplicadas.

**Response Body (503 Service Unavailable):** error con el motor Prolog.

**Response Body (500 Internal Server Error):** error inesperado del servidor.

---

## 2.4 Distribución de carpetas

```
backend/
├── main.py                          # Punto de entrada: crea la app FastAPI, registra routers y CORS
├── exceptions.py                    # Excepciones de dominio personalizadas
├── requirements.txt                 # Dependencias del proyecto
│
├── controllers/
│   ├── __init__.py
│   ├── routes_controller.py         # Endpoints de búsqueda de rutas y conexiones
│   └── cities_controller.py        # Endpoint de alta de nuevas ciudades
│
├── services/
│   ├── __init__.py
│   ├── prolog_service.py            # Lógica de negocio: búsqueda de rutas y conexiones
│   └── city_service.py             # Lógica de negocio: alta de ciudades
│
├── repositories/
│   ├── __init__.py
│   └── prolog_repository.py        # Acceso a datos: comunicación directa con SWI-Prolog
│
├── models/
│   ├── __init__.py
│   └── schemas.py                  # Schemas Pydantic: request/response models
│
└── knowledge/
    └── rutas.pl                    # Base de conocimiento Prolog (hechos y reglas)
```

---

## 2.5 Hechos y reglas Prolog

El archivo `knowledge/rutas.pl` contiene toda la inteligencia de la aplicación. Se divide en:

### Predicado dinámico

```prolog
:- dynamic conectado/3.
```

Declara `conectado/3` como dinámico para permitir la adición de hechos en tiempo de ejecución mediante `assertz`.

### Hechos: `conectado/3`

```prolog
conectado(guatemala, antigua, 45).
conectado(guatemala, escuintla, 65).
conectado(guatemala, chimaltenango, 55).
% ... más hechos
```

Representan una arista **dirigida** del grafo: la ciudad A está conectada a la ciudad B con una distancia D kilómetros.

### Regla: `adyacente/3`

```prolog
adyacente(X, Y, D) :- conectado(X, Y, D).
adyacente(X, Y, D) :- conectado(Y, X, D).
```

Hace el grafo **bidireccional**: si A conecta con B, también B conecta con A con la misma distancia. Esto permite que los hechos `conectado` se definan solo en una dirección.

### Regla: `ciudad_existe/1`

```prolog
ciudad_existe(Ciudad) :- conectado(Ciudad, _, _).
ciudad_existe(Ciudad) :- conectado(_, Ciudad, _).
```

Una ciudad existe si aparece como origen o como destino en algún hecho `conectado`.

### Regla: `listar_ciudades/1` y `todas_las_ciudades/1`

```prolog
listar_ciudades(Ciudades) :- todas_las_ciudades(Ciudades).

todas_las_ciudades(Ciudades) :-
    findall(C, (conectado(C, _, _) ; conectado(_, C, _)), Duplicadas),
    list_to_set(Duplicadas, Ciudades).
```

Recopila todos los nodos del grafo (sin duplicados) usando `findall` y `list_to_set`.

### Regla: `ruta/5` (búsqueda recursiva con control de ciclos)

```prolog
% Caso base: llegada al destino
ruta(Origen, Destino, _Visitados, [Origen], 0) :-
    Origen == Destino.

% Caso recursivo: avanzar a un nodo adyacente no visitado
ruta(Origen, Destino, Visitados, [Origen|Resto], DistanciaTotal) :-
    Origen \== Destino,
    adyacente(Origen, Siguiente, D),
    \+ member(Siguiente, Visitados),
    ruta(Siguiente, Destino, [Origen|Visitados], Resto, DistanciaParcial),
    DistanciaTotal is D + DistanciaParcial.
```

Implementa una **búsqueda en profundidad (DFS)** con lista de nodos visitados para prevenir ciclos infinitos. Acumula la distancia total en cada paso recursivo.

### Regla: `todas_las_rutas/3`

```prolog
todas_las_rutas(Origen, Destino, Rutas) :-
    findall(
        [Ruta, Distancia],
        ruta(Origen, Destino, [Origen], Ruta, Distancia),
        Rutas
    ).
```

Usa `findall` para obtener **todas las soluciones** del predicado `ruta/5` por backtracking, retornando una lista de pares `[Ruta, Distancia]`.

### Regla: `hay_rutas/2`

```prolog
hay_rutas(Origen, Destino) :-
    ruta(Origen, Destino, [Origen], _, _).
```

Verifica en O(1) si existe al menos una ruta (sin calcular todas).

### Regla: `ruta_mas_corta/4`

```prolog
ruta_mas_corta(Origen, Destino, Ruta, Distancia) :-
    findall(
        D-R,
        ruta(Origen, Destino, [Origen], R, D),
        Pares
    ),
    Pares \= [],
    keysort(Pares, [Distancia-Ruta|_]).
```

Recolecta todos los pares `Distancia-Ruta`, los ordena con `keysort` (ordenación por clave, de menor a mayor) y retorna el primero: la ruta más corta.

### Regla: `agregar_conexion/3`

```prolog
agregar_conexion(Origen, Destino, Distancia) :-
    \+ conectado(Origen, Destino, _),
    assertz(conectado(Origen, Destino, Distancia)).

agregar_conexion(Origen, Destino, _) :-
    conectado(Origen, Destino, _),
    !.
```

Agrega dinámicamente un nuevo hecho `conectado/3` a la base de conocimiento en memoria. Si la conexión ya existe, simplemente tiene éxito sin duplicar.

---

## 2.6 Responsabilidades de Prolog

Prolog es el **núcleo inteligente** de la aplicación. Sus responsabilidades son:

- **Representar el grafo de ciudades** como hechos lógicos (`conectado/3`).
- **Implementar la búsqueda exhaustiva de caminos** con control de ciclos mediante DFS recursivo (`ruta/5`).
- **Calcular la ruta óptima** ordenando todos los caminos por distancia y seleccionando el mínimo (`ruta_mas_corta/4`).
- **Mantener la bidireccionalidad** del grafo vía la regla `adyacente/3`, sin necesidad de duplicar hechos.
- **Gestionar la base de conocimiento dinámica**: agregar nuevas conexiones en tiempo de ejecución (`agregar_conexion/3`, `assertz`).
- **Exponer predicados de utilidad** como `ciudad_existe/1`, `listar_ciudades/1` y `hay_rutas/2` que el repositorio Python consulta directamente.

---

## 2.7 Responsabilidades de Python

Python actúa como **puente entre el frontend web y el motor Prolog**. Sus responsabilidades son:

- **Exponer una API REST HTTP** bien documentada y tipada mediante FastAPI.
- **Validar y sanitizar los datos de entrada** usando Pydantic antes de pasarlos a Prolog (nombres de ciudad, distancias positivas, campos requeridos).
- **Normalizar los identificadores**: convertir nombres de ciudad con espacios/mayúsculas a átomos Prolog válidos en `snake_case` minúscula (`PrologRepository.normalizar_ciudad`).
- **Convertir los tipos de datos** entre el mundo Prolog (átomos, listas Prolog) y el mundo Python/JSON (strings, listas Python) en `PrologRepository._prolog_a_python`.
- **Implementar la lógica de negocio** de validación de dominio: verificar que ciudades existen, que origen ≠ destino, que no haya duplicados en conexiones (`PrologService`, `CityService`).
- **Persistir cambios en disco**: escribir los nuevos hechos `conectado/3` al archivo `rutas.pl` para que persistan entre reinicios del servidor (`PrologRepository.persistir_conexion_en_archivo`).
- **Manejar y clasificar errores**: capturar excepciones de Prolog y del dominio y traducirlas a respuestas HTTP con códigos de estado apropiados (400, 404, 503).
- **Gestionar CORS** para permitir peticiones desde el frontend en `localhost`.
- **Mantener una única instancia del repositorio Prolog** mediante el patrón Singleton (`get_prolog_repository`), ya que cargar la base de conocimiento es una operación costosa.

---

## 2.8 Pasos para iniciar la aplicación

### Pre-requisitos

Antes de iniciar, asegúrese de tener instalado:

- **Python 3.11 o superior**
- **SWI-Prolog** (disponible en [https://www.swi-prolog.org/Download.html](https://www.swi-prolog.org/Download.html))
  - En Windows: instalar con el instalador oficial y asegurarse de que `swipl` esté en el `PATH`.
  - En Linux (Ubuntu/Debian): `sudo apt install swi-prolog`
  - En macOS: `brew install swi-prolog`

> **Importante:** PySwip necesita que SWI-Prolog esté instalado en el sistema. Sin SWI-Prolog la aplicación no iniciará.

---

### Paso 1 – Posicionarse en la carpeta del backend

```bash
cd backend
```

---

### Paso 2 – Crear el entorno virtual de Python

```bash
python -m venv venv
```

---

### Paso 3 – Activar el entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

Una vez activado, el prompt del terminal mostrará `(venv)` al inicio.

---

### Paso 4 – Instalar las dependencias

```bash
pip install -r requirements.txt
```

Esto instala: `fastapi`, `uvicorn[standard]`, `pydantic` y `pyswip`.

---

### Paso 5 – Iniciar el servidor

```bash
uvicorn main:app --reload --port 8000
```

- `--reload`: reinicia automáticamente el servidor ante cambios en el código (útil para desarrollo).
- `--port 8000`: puerto en el que escucha la API (debe coincidir con `BASE_URL` del frontend).

El servidor estará disponible en: `http://localhost:8000`

---

### Verificación

Abrir el navegador o usar `curl` para verificar que el backend está funcionando:

```bash
curl http://localhost:8000/health
```

Respuesta esperada:
```json
{"estado": "ok", "motor": "prolog"}
```

La documentación interactiva de la API (Swagger UI) generada automáticamente por FastAPI estará disponible en:

```
http://localhost:8000/docs
```

---

### Iniciar el frontend

El frontend no requiere servidor ni proceso de build. Basta con abrir el archivo `index.html` directamente en el navegador:

```
frontend/index.html
```

O servir la carpeta con cualquier servidor HTTP estático, por ejemplo:

```bash
cd frontend
python -m http.server 5500
```

Y acceder a `http://localhost:5500`.

---

*Manual Técnico generado el 06 de junio de 2026.*
