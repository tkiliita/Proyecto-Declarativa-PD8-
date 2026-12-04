% Interfaz de evaluación para ejecutarse exclusivamente en copias temporales.
:- consult(cargar).
:- consult(evaluacion_rondas).
:- consult('../pruebas/etiquetas').
:- use_module(library(http/json)).
:- initialization(main, main).

main :-
    set_stream(current_output, encoding(utf8)),
    current_prolog_flag(argv, Args),
    catch(ejecutar_evaluacion(Args,Informe), E,
          (message_to_string(E,T),format(user_error,'~w~n',[T]),halt(1))),
    json_write_dict(current_output,Informe), nl.

autorizar(D, borrador) :- !,
    ( oro(D,_) -> true ; throw(error(existence_error(etiquetas_oro,D),_)) ).
autorizar(D, aprobado) :-
    ( referencia_aprobada(D,si) -> true
    ; throw(error(permission_error(evaluar,referencia_no_aprobada,D),
                  context(autorizar/2,'Revisen pruebas/etiquetas.pl antes de evaluar'))) ).

ejecutar_evaluacion([base,D,Modo], Informe) :-
    autorizar(D,Modo),
    linea_base(D,Hs),
    aplicar_correccion(D,0,[],Hs),
    evaluar_estado(D,Informe).
ejecutar_evaluacion([ronda,D,Modo,RAtom,Archivo], Informe) :-
    autorizar(D,Modo),
    atom_number(RAtom,R),integer(R),between(0,3,R),
    reemplazar(D,R,Archivo),
    evaluar_estado(D,Informe).
