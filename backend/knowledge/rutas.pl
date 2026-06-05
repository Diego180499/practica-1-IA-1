% Base de conocimiento: rutas interdepartamentales en Guatemala
% Toda la lógica de búsqueda de rutas reside en este archivo.

:- dynamic conectado/3.

% --- Hechos: conexiones (al menos 10 ciudades, grafo con múltiples rutas) ---

conectado(guatemala, antigua, 45).
conectado(guatemala, escuintla, 65).
conectado(guatemala, chimaltenango, 55).
conectado(guatemala, coban, 220).
conectado(guatemala, chiquimula, 175).

conectado(antigua, chimaltenango, 25).
conectado(antigua, escuintla, 55).

conectado(chimaltenango, solola, 45).
conectado(chimaltenango, escuintla, 70).

conectado(solola, quetzaltenango, 80).

conectado(quetzaltenango, huehuetenango, 65).
conectado(quetzaltenango, mazatenango, 95).

conectado(escuintla, mazatenango, 120).

conectado(coban, flores, 320).
conectado(coban, chiquimula, 150).

conectado(chiquimula, puerto_barrios, 220).
conectado(puerto_barrios, flores, 350).

conectado(huehuetenango, quetzaltenango, 65).

% --- Adyacencia bidireccional ---

adyacente(X, Y, D) :- conectado(X, Y, D).
adyacente(X, Y, D) :- conectado(Y, X, D).

% --- Ciudades ---

ciudad_existe(Ciudad) :- conectado(Ciudad, _, _).
ciudad_existe(Ciudad) :- conectado(_, Ciudad, _).

listar_ciudades(Ciudades) :- todas_las_ciudades(Ciudades).

todas_las_ciudades(Ciudades) :-
    findall(C, (conectado(C, _, _) ; conectado(_, C, _)), Duplicadas),
    list_to_set(Duplicadas, Ciudades).

% --- Búsqueda de rutas con control de ciclos ---

% Caso base: se llegó al destino
ruta(Origen, Destino, _Visitados, [Origen], 0) :-
    Origen == Destino.

% Caso recursivo: avanzar a un adyacente no visitado
ruta(Origen, Destino, Visitados, [Origen|Resto], DistanciaTotal) :-
    Origen \== Destino,
    adyacente(Origen, Siguiente, D),
    \+ member(Siguiente, Visitados),
    ruta(Siguiente, Destino, [Origen|Visitados], Resto, DistanciaParcial),
    DistanciaTotal is D + DistanciaParcial.

% Consulta pública: todas las rutas entre origen y destino
todas_las_rutas(Origen, Destino, Rutas) :-
    findall(
        [Ruta, Distancia],
        ruta(Origen, Destino, [Origen], Ruta, Distancia),
        Rutas
    ).

hay_rutas(Origen, Destino) :-
    ruta(Origen, Destino, [Origen], _, _).

% --- Ruta más corta ---

ruta_mas_corta(Origen, Destino, Ruta, Distancia) :-
    findall(
        D-R,
        ruta(Origen, Destino, [Origen], R, D),
        Pares
    ),
    Pares \= [],
    keysort(Pares, [Distancia-Ruta|_]).

% --- Hechos dinámicos ---

agregar_conexion(Origen, Destino, Distancia) :-
    \+ conectado(Origen, Destino, _),
    assertz(conectado(Origen, Destino, Distancia)).

agregar_conexion(Origen, Destino, _) :-
    conectado(Origen, Destino, _),
    !.
conectado(jalapa, guatemala, 185).
conectado(jalapa, chiquimula, 120).
conectado(zacapa, jalapa, 110).
