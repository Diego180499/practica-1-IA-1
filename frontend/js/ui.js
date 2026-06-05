/**
 * ui.js – Renderizado y manipulación del DOM
 */

/** @type {string[]} */
let ciudadesDisponibles = [];

let toastTimeout = null;

/**
 * Formatea un nombre de ciudad para mostrar al usuario.
 * @param {string} str
 * @returns {string}
 */
function formatearCiudad(str) {
  return str
    .split("_")
    .map((palabra) => palabra.charAt(0).toUpperCase() + palabra.slice(1))
    .join(" ");
}

/**
 * Genera opciones HTML para un select de ciudades.
 * @param {string[]} ciudades
 * @param {boolean} incluirVacio
 * @returns {string}
 */
function generarOpciones(ciudades, incluirVacio = false) {
  let html = incluirVacio ? '<option value="">Seleccionar...</option>' : "";
  ciudades.forEach((ciudad) => {
    html += `<option value="${ciudad}">${formatearCiudad(ciudad)}</option>`;
  });
  return html;
}

/**
 * Pobla todos los selectores de ciudades en la página.
 * @param {string[]} ciudades
 */
function poblarSelectores(ciudades) {
  ciudadesDisponibles = ciudades;

  const selectOrigen = document.getElementById("selectOrigen");
  const selectDestino = document.getElementById("selectDestino");
  const selectConexionOrigen = document.getElementById("selectConexionOrigen");
  const selectConexionDestino = document.getElementById("selectConexionDestino");

  selectOrigen.innerHTML = generarOpciones(ciudades);
  selectDestino.innerHTML = generarOpciones(ciudades);
  selectConexionOrigen.innerHTML = generarOpciones(ciudades, true);
  selectConexionDestino.innerHTML = generarOpciones(ciudades, true);

  actualizarSelectsConexionFila();
}

/**
 * Actualiza los selects de destino en las filas de conexión dinámicas.
 */
function actualizarSelectsConexionFila() {
  const selects = document.querySelectorAll(".conexion-fila select");
  selects.forEach((select) => {
    const valorActual = select.value;
    select.innerHTML = generarOpciones(ciudadesDisponibles, true);
    if (valorActual && ciudadesDisponibles.includes(valorActual)) {
      select.value = valorActual;
    }
  });
}

/**
 * Actualiza el indicador de estado del backend en el header.
 * @param {boolean} online
 */
function actualizarEstadoBackend(online) {
  const dot = document.getElementById("statusDot");
  const label = document.getElementById("statusLabel");
  const banner = document.getElementById("bannerBackend");

  if (online) {
    dot.classList.remove("status-offline");
    dot.classList.add("status-online");
    label.textContent = "Conectado";
    banner.classList.add("hidden");
  } else {
    dot.classList.remove("status-online");
    dot.classList.add("status-offline");
    label.textContent = "Desconectado";
    banner.classList.remove("hidden");
  }
}

/**
 * Valida si origen y destino son distintos; actualiza botones y tooltip.
 */
function validarOrigenDestino() {
  const origen = document.getElementById("selectOrigen").value;
  const destino = document.getElementById("selectDestino").value;
  const mismoDestino = origen && destino && origen === destino;

  const btnBuscarTodas = document.getElementById("btnBuscarTodas");
  const btnRutaCorta = document.getElementById("btnRutaCorta");
  const tooltip = document.getElementById("tooltipMismoDestino");

  btnBuscarTodas.disabled = mismoDestino;
  btnRutaCorta.disabled = mismoDestino;

  if (mismoDestino) {
    tooltip.classList.remove("hidden");
  } else {
    tooltip.classList.add("hidden");
  }
}

/**
 * Muestra u oculta el spinner de carga.
 * @param {boolean} visible
 */
function mostrarSpinner(visible) {
  const spinner = document.getElementById("spinner");
  if (visible) {
    spinner.classList.remove("hidden");
  } else {
    spinner.classList.add("hidden");
  }
}

/**
 * Vacía el panel de resultados.
 */
function limpiarResultados() {
  const panel = document.getElementById("panelResultados");
  panel.innerHTML =
    '<p class="resultados-placeholder">Selecciona origen y destino para buscar rutas.</p>';
}

/**
 * Renderiza un mensaje de error en el panel de resultados.
 * @param {string} mensaje
 */
function renderizarError(mensaje) {
  const panel = document.getElementById("panelResultados");
  panel.innerHTML = `<div class="error-box" role="alert">${mensaje}</div>`;
}

/**
 * Convierte un array de ciudades en una secuencia legible.
 * @param {string[]} ruta
 * @returns {string}
 */
function secuenciaRuta(ruta) {
  return ruta.map(formatearCiudad).join(" → ");
}

/**
 * Renderiza la tarjeta de ruta más corta.
 * @param {object} data
 */
function renderizarRutaCorta(data) {
  const panel = document.getElementById("panelResultados");
  panel.innerHTML = `
    <div class="ruta-corta-card">
      <div class="ruta-corta-header">
        <span aria-hidden="true">✓</span>
        <span>Ruta recomendada</span>
      </div>
      <p class="ruta-corta-secuencia">${secuenciaRuta(data.ruta)}</p>
      <p class="ruta-corta-distancia">
        Distancia total: <strong>${data.distancia} km</strong>
      </p>
    </div>
  `;
}

/**
 * Renderiza la tabla con todas las rutas encontradas.
 * @param {object} data
 */
function renderizarRutas(data) {
  const rutasOrdenadas = [...data.rutas].sort((a, b) => a.distancia - b.distancia);
  const panel = document.getElementById("panelResultados");

  let filas = "";
  rutasOrdenadas.forEach((item, index) => {
    const esMinima = index === 0;
    filas += `
      <tr class="${esMinima ? "ruta-minima" : ""}">
        <td>${index + 1}</td>
        <td>${secuenciaRuta(item.ruta)}</td>
        <td>${item.distancia} km</td>
      </tr>
    `;
  });

  panel.innerHTML = `
    <p class="rutas-contador">Se encontraron ${data.total} ruta${data.total !== 1 ? "s" : ""}.</p>
    <div class="tabla-rutas-wrapper">
      <table class="tabla-rutas">
        <thead>
          <tr>
            <th>#</th>
            <th>Ruta</th>
            <th>Distancia</th>
          </tr>
        </thead>
        <tbody>${filas}</tbody>
      </table>
    </div>
  `;
}

/**
 * Traduce errores del API a mensajes amigables para el usuario.
 * @param {Error} error
 * @param {string} origen
 * @param {string} destino
 * @returns {string}
 */
function mensajeErrorAmigable(error, origen, destino) {
  const origenFmt = formatearCiudad(origen);
  const destinoFmt = formatearCiudad(destino);
  const msg = error.message || "";

  if (error.status === 400) {
    if (msg.toLowerCase().includes("ya existe") || msg.toLowerCase().includes("existe")) {
      return msg;
    }
    return "El origen y destino deben ser distintos.";
  }

  if (error.status === 404) {
    if (msg.toLowerCase().includes("no existe") || msg.toLowerCase().includes("no encontrada")) {
      const match = msg.match(/'([^']+)'/);
      const ciudad = match ? formatearCiudad(match[1]) : "la ciudad indicada";
      return `La ciudad '${ciudad}' no existe en la base de conocimiento.`;
    }
    return `No existe ninguna ruta entre ${origenFmt} y ${destinoFmt}.`;
  }

  if (error.status === 503) {
    return "Error de conexión con el motor Prolog. Intenta de nuevo.";
  }

  return msg || "No se puede conectar al servidor.";
}

/**
 * Muestra una notificación toast temporal.
 * @param {string} mensaje
 * @param {"success"|"error"} tipo
 */
function mostrarToast(mensaje, tipo = "success") {
  const toast = document.getElementById("toast");

  if (toastTimeout) {
    clearTimeout(toastTimeout);
    toast.classList.remove("show");
  }

  toast.textContent = mensaje;
  toast.className = `toast toast-${tipo}`;

  requestAnimationFrame(() => {
    toast.classList.add("show");
  });

  toastTimeout = setTimeout(() => {
    toast.classList.remove("show");
    setTimeout(() => toast.classList.add("hidden"), 300);
  }, 3000);
}

/**
 * Agrega una fila dinámica de conexión al formulario de nueva ciudad.
 */
function agregarFilaConexion() {
  const container = document.getElementById("conexionesContainer");
  const fila = document.createElement("div");
  fila.className = "conexion-fila";

  fila.innerHTML = `
    <div class="form-group">
      <label>Destino</label>
      <select aria-label="Ciudad destino de la conexión">
        ${generarOpciones(ciudadesDisponibles, true)}
      </select>
    </div>
    <div class="form-group">
      <label>Distancia (km)</label>
      <input type="number" min="1" step="1" placeholder="Ej: 45" aria-label="Distancia en kilómetros">
    </div>
    <button type="button" class="btn-danger-sm btn-eliminar-fila" aria-label="Eliminar conexión">✕</button>
  `;

  fila.querySelector(".btn-eliminar-fila").addEventListener("click", () => {
    eliminarFilaConexion(fila);
  });

  container.appendChild(fila);
}

/**
 * Elimina una fila de conexión del formulario.
 * @param {HTMLElement} fila
 */
function eliminarFilaConexion(fila) {
  const container = document.getElementById("conexionesContainer");
  if (container.children.length > 1) {
    fila.remove();
  } else {
    mostrarToast("Debe haber al menos una conexión.", "error");
  }
}

/**
 * Inicializa los acordeones colapsables.
 */
function inicializarAcordeones() {
  document.querySelectorAll(".accordion-header").forEach((header) => {
    header.addEventListener("click", () => {
      const targetId = header.dataset.accordion;
      const content = document.getElementById(targetId);
      const expanded = header.getAttribute("aria-expanded") === "true";

      header.setAttribute("aria-expanded", String(!expanded));

      if (expanded) {
        content.classList.remove("open");
      } else {
        content.classList.add("open");
      }
    });
  });
}
