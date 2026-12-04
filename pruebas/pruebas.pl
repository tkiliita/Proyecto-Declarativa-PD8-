% SWI-Prolog PLUnit. Use generar_casos_prueba.py para aislamiento y CSV.
:- use_module(library(plunit)).
:- consult(casos).

:- begin_tests(pd8).
test(casos_con_respuesta_conocida, [forall(definicion(Id,_))]) :-
    caso_prueba(Id,E,O,Ok),
    assertion(Ok == true),
    assertion(E == O).
:- end_tests(pd8).
