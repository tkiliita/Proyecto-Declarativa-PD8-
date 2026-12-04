% Métricas de conjuntos de hechos; la referencia se revisa por separado.
:- use_module(library(ordsets)).
:- dynamic oro/2.

exactitud(D, P, R, F1) :-
    findall(H, desc(D,H), Desc),
    exactitud_hechos(D, Desc, P, R, F1).

exactitud_hechos(D, Desc, P, R, F1) :-
    sort(Desc, DS),
    findall(H, oro(D,H), Oro), sort(Oro, OS),
    ( OS == [] ->
        throw(error(existence_error(etiquetas_oro,D),
                    context(exactitud_hechos/5,'No hay etiquetas de referencia cargadas')))
    ; true ),
    ord_intersection(DS, OS, I),
    length(I, TP), length(DS, ND), length(OS, NO),
    ( ND =:= 0 -> P = 0.0 ; P is TP / ND ),
    R is TP / NO,
    ( P + R =:= 0 -> F1 = 0.0 ; F1 is 2*P*R/(P+R) ).
