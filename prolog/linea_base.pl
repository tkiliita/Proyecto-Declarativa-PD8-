% Línea base determinista sin IA: tipos observados, nombres temporales y
% niveles geográficos con DF comprobadas. No consulta oro/2 ni desc/2.
:- consult(perfil_base).

temporal(C) :- memberchk(C, [mes,dia]).
temporal(C) :- atom_concat(anio, _, C).
nivel_geo(dpa_provin, 1).
nivel_geo(dpa_canton, 2).
nivel_geo(dpa_parroq, 3).

rol_base(D, C, dimension) :-
    columna_dataset(D,C),
    (temporal(C); nivel_geo(C,_)).
rol_base(D, C, medida) :-
    columna_dataset(D,C),
    tipo_columna(D,C,numerica),
    \+ temporal(C), \+ nivel_geo(C,_).
rol_base(D, C, atributo) :-
    columna_dataset(D,C),
    \+ temporal(C), \+ nivel_geo(C,_),
    \+ tipo_columna(D,C,numerica).

jerarquia_base(D, H, P) :-
    nivel_geo(H, NH), nivel_geo(P, NP),
    NH =:= NP + 1,
    dependencia_verificada(D,H,P).

hecho_base(D, rol(C,R)) :- rol_base(D,C,R).
hecho_base(D, pertenece_a(H,P)) :- jerarquia_base(D,H,P).

linea_base(D, Hechos) :-
    findall(H, hecho_base(D,H), Hs),
    sort(Hs, Hechos).
