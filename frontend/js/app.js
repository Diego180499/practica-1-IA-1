/**
 * app.js – Lógica principal y event listeners
 */

document.addEventListener("DOMContentLoaded", async () => {
  inicializarAcordeones();
  agregarFilaConexion();

  await verificarSaludBackend();
  await cargarCiudades();

  configurarEventListeners();
});

async function verificarSaludBackend() {
  try {
    await checkHealth();
    actualizarEstadoBackend(true);
  } catch {
    actualizarEstadoBackend(false);
  }
}

async function cargarCiudades() {
  try {
    const ciudades = await getCiudades();
    poblarSelectores(ciudades);
    validarOrigenDestino();
  } catch (error) {
    actualizarEstadoBackend(false);
    renderizarError("No se pudo cargar el listado de ciudades. Verifica que el backend esté activo.");
  }
}

function configurarEventListeners() {
  document.getElementById("selectOrigen").addEventListener("change", validarOrigenDestino);
  document.getElementById("selectDestino").addEventListener("change", validarOrigenDestino);

  document.getElementById("btnBuscarTodas").addEventListener("click", handleBuscarTodas);
  document.getElementById("btnRutaCorta").addEventListener("click", handleRutaCorta);
  document.getElementById("btnLimpiar").addEventListener("click", handleLimpiar);

  document.getElementById("btnAgregarConexionFila").addEventListener("click", agregarFilaConexion);
  document.getElementById("formCiudad").addEventListener("submit", handleGuardarCiudad);
  document.getElementById("formConexion").addEventListener("submit", handleAgregarConexion);
}

function obtenerOrigenDestino() {
  return {
    origen: document.getElementById("selectOrigen").value,
    destino: document.getElementById("selectDestino").value,
  };
}

function validarBusqueda(origen, destino) {
  if (!origen || !destino) {
    renderizarError("Selecciona origen y destino antes de buscar.");
    return false;
  }
  if (origen === destino) {
    renderizarError("El origen y destino deben ser distintos.");
    return false;
  }
  return true;
}

async function handleBuscarTodas() {
  const { origen, destino } = obtenerOrigenDestino();
  if (!validarBusqueda(origen, destino)) return;

  mostrarSpinner(true);
  limpiarResultados();

  try {
    const data = await buscarRutas(origen, destino);
    renderizarRutas(data);
  } catch (error) {
    renderizarError(mensajeErrorAmigable(error, origen, destino));
  } finally {
    mostrarSpinner(false);
  }
}

async function handleRutaCorta() {
  const { origen, destino } = obtenerOrigenDestino();
  if (!validarBusqueda(origen, destino)) return;

  mostrarSpinner(true);
  limpiarResultados();

  try {
    const data = await rutaCorta(origen, destino);
    renderizarRutaCorta(data);
  } catch (error) {
    renderizarError(mensajeErrorAmigable(error, origen, destino));
  } finally {
    mostrarSpinner(false);
  }
}

function handleLimpiar() {
  const selectOrigen = document.getElementById("selectOrigen");
  const selectDestino = document.getElementById("selectDestino");

  if (selectOrigen.options.length > 0) selectOrigen.selectedIndex = 0;
  if (selectDestino.options.length > 0) selectDestino.selectedIndex = 0;

  limpiarResultados();
  validarOrigenDestino();
}

function normalizarNombreCiudad(nombre) {
  return nombre.trim().toLowerCase().replace(/\s+/g, "_");
}

function validarNombreCiudad(nombre) {
  if (nombre.length < 2) {
    return "El nombre de la ciudad debe tener al menos 2 caracteres.";
  }
  if (!/^[a-záéíóúñü\s_]+$/i.test(nombre)) {
    return "El nombre solo puede contener letras y espacios.";
  }
  return null;
}

function leerConexionesFormulario() {
  const filas = document.querySelectorAll(".conexion-fila");
  const conexiones = [];

  for (const fila of filas) {
    const destino = fila.querySelector("select").value;
    const distancia = parseInt(fila.querySelector("input").value, 10);

    if (!destino) {
      return { error: "Selecciona el destino en todas las conexiones." };
    }
    if (!distancia || distancia <= 0) {
      return { error: "La distancia debe ser un número entero mayor a 0." };
    }

    conexiones.push({ destino, distancia });
  }

  if (conexiones.length === 0) {
    return { error: "Debes agregar al menos una conexión." };
  }

  return { conexiones };
}

async function handleGuardarCiudad(event) {
  event.preventDefault();

  const nombreRaw = document.getElementById("inputNombreCiudad").value;
  const errorNombre = validarNombreCiudad(nombreRaw);
  if (errorNombre) {
    mostrarToast(errorNombre, "error");
    return;
  }

  const ciudad = normalizarNombreCiudad(nombreRaw);
  const resultado = leerConexionesFormulario();

  if (resultado.error) {
    mostrarToast(resultado.error, "error");
    return;
  }

  try {
    const data = await agregarCiudad(ciudad, resultado.conexiones);
    mostrarToast(data.mensaje || "Ciudad agregada correctamente", "success");

    document.getElementById("formCiudad").reset();
    document.getElementById("conexionesContainer").innerHTML = "";
    agregarFilaConexion();

    await cargarCiudades();
  } catch (error) {
    if (error.status === 400 && error.message.toLowerCase().includes("existe")) {
      mostrarToast(`La ciudad '${formatearCiudad(ciudad)}' ya existe en la base.`, "error");
    } else {
      mostrarToast(error.message || "Error al agregar la ciudad.", "error");
    }
  }
}

async function handleAgregarConexion(event) {
  event.preventDefault();

  const origen = document.getElementById("selectConexionOrigen").value;
  const destino = document.getElementById("selectConexionDestino").value;
  const distancia = parseInt(document.getElementById("inputDistanciaConexion").value, 10);

  if (!origen || !destino) {
    mostrarToast("Selecciona origen y destino.", "error");
    return;
  }
  if (origen === destino) {
    mostrarToast("El origen y destino deben ser distintos.", "error");
    return;
  }
  if (!distancia || distancia <= 0) {
    mostrarToast("La distancia debe ser un número entero mayor a 0.", "error");
    return;
  }

  try {
    const data = await agregarConexion(origen, destino, distancia);
    mostrarToast(data.mensaje || "Conexión agregada correctamente", "success");
    document.getElementById("formConexion").reset();
    await cargarCiudades();
  } catch (error) {
    mostrarToast(error.message || "Error al agregar la conexión.", "error");
  }
}
