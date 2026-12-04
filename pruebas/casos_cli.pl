% Reporta las observaciones REALES de Prolog (no resultados pregrabados).
:- consult(casos).
:- use_module(library(http/json)).
:- initialization(main, main).

main :-
    set_stream(current_output,encoding(utf8)),
    findall(_{caso:Id,esperado:ET,obtenido:OT,ok:Ok},
            (caso_prueba(Id,E,O,Ok),term_string(E,ET),term_string(O,OT)), Filas),
    json_write_dict(current_output, _{casos:Filas}),
    nl.
