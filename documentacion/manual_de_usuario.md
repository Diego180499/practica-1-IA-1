# Manual de Usuario – Rutas Guatemala
### Sistema de Rutas Interdepartamentales
**Práctica 1 – Inteligencia Artificial | 2026**

---

## Tabla de Contenidos

1. [Introducción](#1-introducción)
2. [Requisitos para usar la aplicación](#2-requisitos-para-usar-la-aplicación)
3. [Descripción general de la interfaz](#3-descripción-general-de-la-interfaz)
4. [Indicador de estado del servidor](#4-indicador-de-estado-del-servidor)
5. [Descripción de botones](#5-descripción-de-botones)
6. [Cómo usar la aplicación](#6-cómo-usar-la-aplicación)
   - [6.1 Cómo listar las ciudades disponibles](#61-cómo-listar-las-ciudades-disponibles)
   - [6.2 Cómo buscar todas las rutas entre dos ciudades](#62-cómo-buscar-todas-las-rutas-entre-dos-ciudades)
   - [6.3 Cómo buscar la ruta más corta entre dos ciudades](#63-cómo-buscar-la-ruta-más-corta-entre-dos-ciudades)
   - [6.4 Cómo agregar una nueva ciudad](#64-cómo-agregar-una-nueva-ciudad)
   - [6.5 Cómo conectar dos ciudades existentes](#65-cómo-conectar-dos-ciudades-existentes)
   - [6.6 Cómo limpiar la búsqueda](#66-cómo-limpiar-la-búsqueda)
7. [Mensajes de notificación (Toasts)](#7-mensajes-de-notificación-toasts)
8. [Mensajes de error y cómo resolverlos](#8-mensajes-de-error-y-cómo-resolverlos)
9. [Preguntas frecuentes](#9-preguntas-frecuentes)

---

## 1. Introducción

**Rutas Guatemala** es una aplicación web para consultar, calcular y gestionar rutas interdepartamentales en Guatemala. Permite al usuario:

- Consultar **todas las rutas posibles** entre dos ciudades y sus distancias.
- Obtener la **ruta más corta** entre dos ciudades.
- **Agregar nuevas ciudades** al sistema con sus conexiones.
- **Conectar ciudades** ya existentes indicando la distancia entre ellas.

La aplicación se conecta a un servidor backend que contiene la base de conocimiento con las ciudades y rutas. Si el servidor no está activo, la aplicación lo indica visualmente.

---

## 2. Requisitos para usar la aplicación

- Tener un navegador web moderno (Google Chrome, Mozilla Firefox, Microsoft Edge, Safari).
- El servidor backend debe estar en ejecución en `http://localhost:8000`.
- No se requiere instalación adicional ni registro de usuario.

---

## 3. Descripción general de la interfaz

Al abrir la aplicación, el usuario verá las siguientes secciones de arriba hacia abajo:

```
┌──────────────────────────────────────────────────┐
│  HEADER: Título + Indicador de estado            │
├──────────────────────────────────────────────────┤
│  [BANNER DE ERROR] (solo visible si el           │
│   backend no está disponible)                    │
├──────────────────────────────────────────────────┤
│  PANEL DE BÚSQUEDA                               │
│  • Selector de Origen                            │
│  • Selector de Destino                           │
│  • [Ver todas las rutas] [Ruta más corta]        │
│    [Limpiar]                                     │
├──────────────────────────────────────────────────┤
│  PANEL DE RESULTADOS                             │
│  (muestra resultados de la búsqueda)             │
├──────────────────────────────────────────────────┤
│  ACORDEÓN: Agregar nueva ciudad                  │
├──────────────────────────────────────────────────┤
│  ACORDEÓN: Conectar ciudades existentes          │
├──────────────────────────────────────────────────┤
│  FOOTER                                          │
└──────────────────────────────────────────────────┘
```

---

## 4. Indicador de estado del servidor

En la esquina superior derecha del encabezado se encuentra el **indicador de estado**:

| Indicador | Significado |
|---|---|
| 🟢 **Conectado** | El servidor backend está activo y la aplicación funciona con normalidad. |
| 🔴 **Desconectado** | No se puede alcanzar el servidor. Las búsquedas y operaciones no están disponibles. |

Cuando el servidor está desconectado, también aparece un **banner rojo** en la parte superior de la página con el mensaje:

> _"No se puede conectar al servidor backend."_

**¿Qué hacer si aparece el banner rojo?**
Verificar que el servidor backend esté iniciado correctamente antes de continuar usando la aplicación.

---

## 5. Descripción de botones

### Panel de búsqueda

| Botón | Descripción |
|---|---|
| **Ver todas las rutas** | Consulta y muestra en una tabla todas las rutas posibles entre la ciudad de origen y la ciudad de destino seleccionadas. Las rutas se ordenan de menor a mayor distancia. La ruta de menor distancia aparece resaltada en verde. |
| **Ruta más corta** | Consulta y muestra únicamente la ruta de menor distancia entre las dos ciudades seleccionadas, junto con la distancia total en kilómetros. |
| **Limpiar** | Resetea los selectores de origen y destino a su valor inicial y vacía el panel de resultados. |

> **Nota:** Los botones **Ver todas las rutas** y **Ruta más corta** se deshabilitan automáticamente si el origen y el destino seleccionados son la misma ciudad.

---

### Acordeón "Agregar nueva ciudad"

| Botón | Descripción |
|---|---|
| **Agregar otra conexión** | Añade una nueva fila al formulario para definir una conexión adicional hacia otra ciudad ya existente. Se pueden agregar tantas conexiones como se necesite. |
| **✕ (eliminar fila)** | Elimina la fila de conexión correspondiente. No se puede eliminar si solo queda una fila (debe existir al menos una conexión). |
| **Guardar ciudad** | Envía al servidor la nueva ciudad con todas sus conexiones definidas. Si la operación es exitosa, la ciudad queda registrada y los selectores de la aplicación se actualizan automáticamente. |

---

### Acordeón "Conectar ciudades existentes"

| Botón | Descripción |
|---|---|
| **Agregar conexión** | Envía al servidor la nueva conexión entre las dos ciudades seleccionadas con la distancia indicada. Si es exitosa, la conexión queda registrada inmediatamente. |

---

### Acordeones (cabeceras)

| Elemento | Descripción |
|---|---|
| **Agregar nueva ciudad ▼** | Clic para desplegar u ocultar el formulario de alta de ciudades. |
| **Conectar ciudades existentes ▼** | Clic para desplegar u ocultar el formulario de conexión entre ciudades. |

---

## 6. Cómo usar la aplicación

---

### 6.1 Cómo listar las ciudades disponibles

Las ciudades disponibles se cargan **automáticamente** al abrir la aplicación. Aparecen como opciones en los selectores de **Origen** y **Destino** del panel de búsqueda, y también en los formularios de los acordeones.

No es necesario realizar ninguna acción adicional para ver las ciudades. Si la lista aparece vacía o con el texto "Cargando ciudades...", significa que el servidor no está disponible.

---

### 6.2 Cómo buscar todas las rutas entre dos ciudades

Este servicio muestra una tabla con **todas las rutas posibles** entre dos ciudades, ordenadas de la más corta a la más larga.

**Pasos:**

1. En el **Panel de búsqueda**, seleccionar la ciudad de partida en el selector **Origen**.
2. Seleccionar la ciudad de llegada en el selector **Destino**.
3. Hacer clic en el botón **"Ver todas las rutas"**.
4. Esperar a que el spinner de carga desaparezca.
5. Revisar los resultados en el **Panel de resultados**.

**¿Qué muestra el resultado?**

- Un contador indicando cuántas rutas fueron encontradas (por ejemplo: _"Se encontraron 3 rutas."_).
- Una tabla con las columnas: **#** (número de ruta), **Ruta** (secuencia de ciudades), **Distancia** (en kilómetros).
- La primera fila (ruta de menor distancia) aparece **resaltada en verde**.

**Ejemplo de resultado:**

| # | Ruta | Distancia |
|---|---|---|
| 1 | Guatemala → Chimaltenango → Sololá → Quetzaltenango | 180 km |
| 2 | Guatemala → Antigua → Chimaltenango → Sololá → Quetzaltenango | 195 km |

> **Importante:** El origen y el destino deben ser ciudades diferentes. Si se selecciona la misma ciudad en ambos selectores, los botones de búsqueda se deshabilitan y aparece el mensaje: _"El origen y el destino deben ser distintos."_

---

### 6.3 Cómo buscar la ruta más corta entre dos ciudades

Este servicio calcula y muestra **únicamente la ruta óptima** (de menor distancia) entre dos ciudades.

**Pasos:**

1. En el **Panel de búsqueda**, seleccionar la ciudad de partida en el selector **Origen**.
2. Seleccionar la ciudad de llegada en el selector **Destino**.
3. Hacer clic en el botón **"Ruta más corta"**.
4. Esperar a que el spinner de carga desaparezca.
5. Revisar el resultado en el **Panel de resultados**.

**¿Qué muestra el resultado?**

Una tarjeta verde con el encabezado **"✓ Ruta recomendada"** que contiene:
- La secuencia completa de ciudades de la ruta (por ejemplo: _Guatemala → Chimaltenango → Sololá → Quetzaltenango_).
- La distancia total en kilómetros (por ejemplo: _Distancia total: **180 km**_).

**Ejemplo de resultado:**

```
✓ Ruta recomendada
Guatemala → Chimaltenango → Sololá → Quetzaltenango
Distancia total: 180 km
```

---

### 6.4 Cómo agregar una nueva ciudad

Este servicio permite registrar una **ciudad nueva** en el sistema, junto con sus conexiones hacia ciudades ya existentes.

**Pasos:**

1. Hacer clic en el acordeón **"Agregar nueva ciudad"** para desplegarlo.
2. En el campo **"Nombre de la ciudad"**, escribir el nombre de la nueva ciudad (mínimo 2 letras, solo letras y espacios).
3. En la sección **"Conexiones"**, completar la primera fila de conexión:
   - Seleccionar una ciudad de destino en el selector **"Destino"**.
   - Ingresar la distancia en kilómetros en el campo **"Distancia (km)"** (debe ser un número entero mayor a 0).
4. Si la nueva ciudad se conecta con más de una ciudad, hacer clic en **"+ Agregar otra conexión"** y completar la nueva fila.
5. Para eliminar una fila de conexión, hacer clic en el botón **"✕"** de esa fila.
6. Una vez completado el formulario, hacer clic en **"Guardar ciudad"**.
7. Si la operación es exitosa, aparece una notificación verde en la esquina inferior derecha y los selectores se actualizan automáticamente con la nueva ciudad.

**Reglas importantes:**

- El nombre de la ciudad solo puede contener letras y espacios (sin números ni caracteres especiales).
- Debe definirse **al menos una conexión** para poder guardar la ciudad.
- La ciudad de destino en las conexiones debe ser una ciudad **ya existente** en el sistema.
- No se puede conectar la nueva ciudad consigo misma.
- No se puede registrar una ciudad que ya exista en el sistema.

**Ejemplo:**

Para agregar la ciudad **"Jalapa"** conectada con **"Guatemala"** (185 km) y **"Chiquimula"** (120 km):

1. Nombre de la ciudad: `jalapa`
2. Fila 1 → Destino: `Guatemala`, Distancia: `185`
3. Clic en **"+ Agregar otra conexión"**
4. Fila 2 → Destino: `Chiquimula`, Distancia: `120`
5. Clic en **"Guardar ciudad"**

---

### 6.5 Cómo conectar dos ciudades existentes

Este servicio permite crear una **nueva conexión** (ruta directa) entre dos ciudades que ya están registradas en el sistema.

**Pasos:**

1. Hacer clic en el acordeón **"Conectar ciudades existentes"** para desplegarlo.
2. En el selector **"Origen"**, seleccionar la primera ciudad.
3. En el selector **"Destino"**, seleccionar la segunda ciudad.
4. En el campo **"Distancia (km)"**, ingresar la distancia entre ambas ciudades (número entero mayor a 0).
5. Hacer clic en el botón **"Agregar conexión"**.
6. Si la operación es exitosa, aparece una notificación verde confirmando que la conexión fue registrada.

**Reglas importantes:**

- El origen y el destino deben ser ciudades **diferentes**.
- La distancia debe ser un número entero **mayor a 0**.
- Ambas ciudades deben existir previamente en el sistema.

**Ejemplo:**

Para conectar **"Escuintla"** con **"Mazatenango"** a una distancia de 120 km:

1. Origen: `Escuintla`
2. Destino: `Mazatenango`
3. Distancia: `120`
4. Clic en **"Agregar conexión"**

---

### 6.6 Cómo limpiar la búsqueda

Si desea resetear los campos de búsqueda y vaciar el panel de resultados:

1. Hacer clic en el botón **"Limpiar"** en el panel de búsqueda.
2. Los selectores de Origen y Destino volverán a su primera opción.
3. El panel de resultados mostrará el mensaje inicial: _"Selecciona origen y destino para buscar rutas."_

---

## 7. Mensajes de notificación (Toasts)

Después de operaciones de escritura (agregar ciudad o conexión), la aplicación muestra una **notificación emergente** en la esquina inferior derecha de la pantalla que desaparece automáticamente a los 3 segundos.

| Color | Tipo | Significado |
|---|---|---|
| 🟢 Verde | Éxito | La operación se realizó correctamente. |
| 🔴 Rojo | Error | Ocurrió un problema. El mensaje explica la causa. |

**Ejemplos de mensajes de éxito:**
- _"Ciudad agregada correctamente"_
- _"Conexión agregada correctamente"_

**Ejemplos de mensajes de error:**
- _"El nombre de la ciudad debe tener al menos 2 caracteres."_
- _"Selecciona el destino en todas las conexiones."_
- _"La distancia debe ser un número entero mayor a 0."_
- _"Debe haber al menos una conexión."_

---

## 8. Mensajes de error y cómo resolverlos

| Mensaje | Causa | Solución |
|---|---|---|
| _"No se puede conectar al servidor."_ | El backend no está en ejecución. | Iniciar el servidor backend y recargar la página. |
| _"No se pudo cargar el listado de ciudades."_ | El backend no respondió al inicio. | Verificar que el servidor esté activo. |
| _"Selecciona origen y destino antes de buscar."_ | Se presionó un botón de búsqueda sin seleccionar ambas ciudades. | Seleccionar una ciudad en cada selector. |
| _"El origen y destino deben ser distintos."_ | Se seleccionó la misma ciudad en Origen y Destino. | Seleccionar ciudades diferentes. |
| _"La ciudad '...' no existe en la base de conocimiento."_ | Se ingresó o seleccionó una ciudad que no está registrada. | Usar solo ciudades del listado disponible. |
| _"No existe ninguna ruta entre ... y ..."_ | No hay camino posible entre las dos ciudades en el grafo. | Verificar que existan conexiones entre esas ciudades o agregar nuevas conexiones. |
| _"La ciudad '...' ya existe en la base."_ | Se intentó agregar una ciudad con un nombre que ya está registrado. | Usar un nombre diferente para la nueva ciudad. |
| _"Error de conexión con el motor Prolog."_ | El motor de búsqueda del backend presentó un fallo interno. | Reiniciar el servidor backend. |
| _"El nombre solo puede contener letras y espacios."_ | El nombre de ciudad ingresado contiene caracteres no permitidos. | Usar únicamente letras del alfabeto español y espacios. |

---

## 9. Preguntas frecuentes

**¿Por qué los botones "Ver todas las rutas" y "Ruta más corta" aparecen deshabilitados?**
Porque se seleccionó la misma ciudad como origen y destino. Seleccionar ciudades diferentes para habilitarlos.

**¿Las conexiones son bidireccionales?**
Sí. Al registrar una conexión de ciudad A hacia ciudad B, el sistema automáticamente considera también la ruta de B hacia A con la misma distancia. No es necesario registrarla dos veces.

**¿Los cambios (nuevas ciudades y conexiones) persisten si cierro el navegador?**
Sí. Los cambios se guardan en el servidor backend. Al volver a abrir la aplicación, las ciudades y conexiones agregadas seguirán disponibles siempre que el servidor esté activo.

**¿Puedo agregar una ciudad sin conexiones?**
No. El sistema requiere al menos una conexión para registrar una ciudad nueva, ya que una ciudad sin conexiones no puede aparecer en ninguna búsqueda de rutas.

**¿Qué pasa si el servidor se reinicia? ¿Se pierden los datos?**
No. Las nuevas ciudades y conexiones se persisten automáticamente en el archivo de base de conocimiento del servidor. Al reiniciar, los datos siguen disponibles.

**¿Los nombres de ciudad son sensibles a mayúsculas?**
No. La aplicación normaliza automáticamente los nombres ingresados (los convierte a minúsculas y reemplaza espacios por guiones bajos) antes de enviarlos al servidor. Por ejemplo, "Santa Rosa" y "santa rosa" se tratan igual.

**¿Cuántas conexiones puedo agregar al crear una ciudad?**
No hay límite. Puede agregar tantas filas de conexión como necesite usando el botón **"+ Agregar otra conexión"**.

---

*Manual de Usuario generado el 06 de junio de 2026.*
