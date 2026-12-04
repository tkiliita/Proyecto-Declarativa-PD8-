% Envoltorio de reproducción: no altera reglas.pl.
% Cada proceso abre la misma base AISLADA por el script Python.
:- consult(cargar).
:- use_module(library(http/json)).
:- initialization(main, main).

main :-
    set_stream(current_output, encoding(utf8)),
    current_prolog_flag(argv, [D, RAtom, Archivo]),
    atom_number(RAtom, R),
    integer(R), between(0, 3, R),
    reemplazar(D, R, Archivo),
    findall(H, desc(D,H), Hs), sort(Hs, Hechos),
    contradicciones(D, Cs),
    findall(H, historial(D,R,retirado,H), Retirados),
    findall(H, historial(D,R,agregado,H), Agregados),
    maplist(texto_hecho(D), Hechos, HT),
    maplist(term_string, Cs, CT),
    maplist(term_string, Retirados, RT),
    maplist(term_string, Agregados, AT),
    explicar_todas(Cs, ET),
    json_write_dict(current_output, _{ronda:R, hechos:HT,
        contradicciones:CT, explicaciones:ET, retirados:RT, agregados:AT}),
    nl.
texto_hecho(D,H,T) :- format(string(T), '~q.', [hecho(D,H)]).
