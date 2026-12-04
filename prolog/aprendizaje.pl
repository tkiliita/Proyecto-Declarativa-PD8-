% aprendizaje.pl -- conocimiento persistente (library(persistency)).
% desc/2      : descripcion ACTUAL del dataset segun la IA (hechos).
% historial/4 : que se retiro/agrego en cada ronda (para el articulo).
% Formas de Hecho: pertenece_a(Hijo,Padre) | rol(Columna, medida|dimension|atributo)
:- use_module(library(persistency)).
:- use_module(library(ordsets)).

:- persistent
       desc(dataset:atom, hecho:any),
       historial(dataset:atom, ronda:integer, accion:atom, hecho:any).

:- prolog_load_context(directory, Dir),
   directory_file_path(Dir, '../conocimiento/aprendido.db', Archivo),
   db_attach(Archivo, []).

% aplicar_correccion(+D, +Ronda, +Retirar, +Agregar)
% retract/assert (via persistency) y registro en el historial.
aplicar_correccion(D, Ronda, Retirar, Agregar) :-
    forall(member(H, Retirar),
           (   retract_desc(D, H)
           ->  assert_historial(D, Ronda, retirado, H)
           ;   true )),
    forall(member(H, Agregar),
           (   desc(D, H)
           ->  true
           ;   assert_desc(D, H),
               assert_historial(D, Ronda, agregado, H) )).

% leer_hechos(+Archivo, +D, -Hechos): lee terminos hecho(D,H) de un archivo.
% Recursivo sobre el flujo: caso base end_of_file, caso recursivo el resto.
leer_hechos(Archivo, D, Hechos) :-
    setup_call_cleanup(open(Archivo, read, S, [encoding(utf8)]),
                       leer_terminos(S, D, Hechos),
                       close(S)),
    ( Hechos == [] -> throw(error(domain_error(descripcion_no_vacia, Archivo), _))
    ; true ).

% Solo se leen datos; nunca se ejecuta codigo de la IA.
% Se rechaza toda la entrada antes de cambiar la base si existe un termino invalido.
leer_terminos(S, D, Hechos) :-
    read_term(S, T, []),
    (   T == end_of_file
    ->  Hechos = []
    ;   ground(T), T = hecho(D, H), hecho_valido(H)
    ->  Hechos = [H|Resto],
        leer_terminos(S, D, Resto)
    ;   throw(error(domain_error(hecho_pd8, T), _))
    ).

hecho_valido(pertenece_a(Hijo, Padre)) :-
    atom(Hijo), atom(Padre).
hecho_valido(rol(Columna, Rol)) :-
    atom(Columna), memberchk(Rol, [medida, dimension, atributo]).

% reemplazar(+D, +Ronda, +Archivo): la IA devolvio una descripcion nueva.
% Se retira lo que ya no esta y se agrega lo nuevo (con historial).
reemplazar(D, Ronda, Archivo) :-
    leer_hechos(Archivo, D, Nuevos0),
    sort(Nuevos0, Nuevos),
    findall(H, desc(D, H), Viejos0),
    sort(Viejos0, Viejos),
    ord_subtract(Viejos, Nuevos, Retirar),
    ord_subtract(Nuevos, Viejos, Agregar),
    aplicar_correccion(D, Ronda, Retirar, Agregar).
