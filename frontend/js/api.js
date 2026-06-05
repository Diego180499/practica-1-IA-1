/**
 * api.js – Comunicación con el backend FastAPI
 */

const BASE_URL = "http://localhost:8000";

/**
 * Realiza una petición fetch y maneja errores del backend.
 * @param {string} endpoint
 * @param {RequestInit} options
 * @returns {Promise<unknown>}
 */
async function apiRequest(endpoint, options = {}) {
  let response;

  try {
    response = await fetch(`${BASE_URL}${endpoint}`, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
  } catch {
    throw new Error("No se puede conectar al servidor.");
  }

  if (response.ok) {
    if (response.status === 204) return null;
    return response.json();
  }

  let detail = "Error desconocido del servidor.";
  try {
    const body = await response.json();
    if (body.detail) {
      detail = typeof body.detail === "string"
        ? body.detail
        : JSON.stringify(body.detail);
    } else if (body.mensaje) {
      detail = body.mensaje;
    }
  } catch {
    detail = `Error del servidor (${response.status}).`;
  }

  const error = new Error(detail);
  error.status = response.status;
  throw error;
}

/** @returns {Promise<{estado: string, motor: string}>} */
async function checkHealth() {
  return apiRequest("/health");
}

/** @returns {Promise<string[]>} */
async function getCiudades() {
  const data = await apiRequest("/ciudades");
  return data.ciudades;
}

/**
 * @param {string} origen
 * @param {string} destino
 * @returns {Promise<object>}
 */
async function buscarRutas(origen, destino) {
  return apiRequest("/rutas", {
    method: "POST",
    body: JSON.stringify({ origen, destino }),
  });
}

/**
 * @param {string} origen
 * @param {string} destino
 * @returns {Promise<object>}
 */
async function rutaCorta(origen, destino) {
  return apiRequest("/ruta-corta", {
    method: "POST",
    body: JSON.stringify({ origen, destino }),
  });
}

/**
 * @param {string} ciudad
 * @param {Array<{destino: string, distancia: number}>} conexiones
 * @returns {Promise<object>}
 */
async function agregarCiudad(ciudad, conexiones) {
  return apiRequest("/ciudades", {
    method: "POST",
    body: JSON.stringify({ ciudad, conexiones }),
  });
}

/**
 * @param {string} origen
 * @param {string} destino
 * @param {number} distancia
 * @returns {Promise<object>}
 */
async function agregarConexion(origen, destino, distancia) {
  return apiRequest("/ciudad", {
    method: "POST",
    body: JSON.stringify({ origen, destino, distancia }),
  });
}
