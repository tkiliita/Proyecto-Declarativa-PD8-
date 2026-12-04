% reglas.pl -- detecta contradicciones en la descripcion que dio la IA.

% ---- Recursividad sobre el dominio: ciclos en jerarquias ----
% ciclo(+D, ?Camino): un nodo vuelve a si mismo siguiendo pertenece_a/2.
ciclo(D, [N|Camino]) :-
    desc(D, pertenece_a(N, _)),
    ruta(D, N, N, [N], Camino).

% ruta(D, Actual, Meta, Visitados, Camino)
ruta(D, A, Meta, _, [Meta]) :-                 % caso base: arista directa
    desc(D, pertenece_a(A, Meta)).
ruta(D, A, Meta, Vis, [B|R]) :-                % caso recursivo
    desc(D, pertenece_a(A, B)),
    B \== Meta,
    \+ memberchk(B, Vis),                      % negacion por fallo: evita bucle infinito
    ruta(D, B, Meta, [B|Vis], R).

% ---- Contradicciones ----
% Columnas referenciadas por una descripción. El esquema viene del Excel.
columna_mencionada(D, C) :- desc(D, rol(C, _)).
columna_mencionada(D, C) :- desc(D, pertenece_a(C, _)).
columna_mencionada(D, C) :- desc(D, pertenece_a(_, C)).

% Cada ciclo se reporta una sola vez (desde su nodo menor).
contradiccion(D, ciclo(Camino)) :-
    ciclo(D, Camino),
    sort(Camino, [Min|_]),
    Camino = [Min|_].
contradiccion(D, doble_rol(C, R1, R2)) :-
    desc(D, rol(C, R1)),
    desc(D, rol(C, R2)),
    R1 @< R2.
% OJO: un nodo con dos padres no siempre es error (dia -> mes y dia -> semana).
% Decidan en el grupo si es contradiccion o solo advertencia y justifiquenlo.
contradiccion(D, padre_multiple(H, P1, P2)) :-
    desc(D, pertenece_a(H, P1)),
    desc(D, pertenece_a(H, P2)),
    P1 @< P2.
contradiccion(D, medida_en_jerarquia(C)) :-
    desc(D, rol(C, medida)),
    (   desc(D, pertenece_a(C, _))
    ;   desc(D, pertenece_a(_, C))
    ).

% Solo contrasta el esquema si se ha cargado un catálogo del dataset.
contradiccion(D, columna_desconocida(C)) :-
    columna_mencionada(D, C),
    once(columna_dataset(D, _)),
    \+ columna_dataset(D, C).

% V2: una arista de agrupacion simple requiere una dependencia funcional.
% Solo se señala un error si la auditoría del Excel REFUTÓ esa dependencia.
contradiccion(D, jerarquia_no_funcional(H, P)) :-
    desc(D, pertenece_a(H, P)),
    dependencia_refutada(D, H, P).

contradicciones(D, Lista) :-
    findall(X, contradiccion(D, X), L0),       % segundo orden
    sort(L0, Lista).

% ---- Explicaciones (se devuelven a la IA) ----
explicar(ciclo(C), T) :-
    atomic_list_concat(C, ' -> ', S),
    format(atom(T), 'Hay un ciclo en la jerarquia: ~w. Una jerarquia no puede volver a su punto de partida.', [S]).
explicar(doble_rol(C, R1, R2), T) :-
    format(atom(T), 'La columna ~w aparece como ~w y como ~w a la vez.', [C, R1, R2]).
explicar(padre_multiple(H, P1, P2), T) :-
    format(atom(T), '~w pertenece a ~w y tambien a ~w. Revisa si es correcto.', [H, P1, P2]).
explicar(medida_en_jerarquia(C), T) :-
    format(atom(T), '~w es una medida pero participa en una jerarquia (las jerarquias son de dimensiones).', [C]).

explicar(columna_desconocida(C), T) :-
    format(atom(T), 'La columna ~w no existe en el esquema observado del Excel. Usa solo las columnas originales.', [C]).

explicar(jerarquia_no_funcional(H, P), T) :-
    format(atom(T), 'En el Excel, ~w no determina un unico valor de ~w. La dependencia funcional fue refutada: elimina esta arista de agrupacion entre columnas simples. No inventes columnas nuevas; usa solo las existentes.', [H,P]).

% Recursion sobre listas.
explicar_todas([], []).
explicar_todas([C|Cs], [T|Ts]) :-
    explicar(C, T),
    explicar_todas(Cs, Ts).

% prompt_correccion(+D, -Texto): mensaje que se pega a la IA en cada ronda.
prompt_correccion(D, Texto) :-
    contradicciones(D, Cs),
    explicar_todas(Cs, Ts),
    atomic_list_concat(Ts, '\n- ', Cuerpo),
    format(atom(Texto),
           'Tu descripcion del dataset ~w tiene contradicciones:\n- ~w\nCorrigela y devuelve la descripcion completa como hechos hecho(~w, ...).',
           [D, Cuerpo, D]).
