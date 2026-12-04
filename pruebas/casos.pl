% Casos conocidos, independientes del experimento real.
% Ejecutarlos en una copia aislada, NO en la base de producción.
:- consult('../prolog/cargar').
:- consult('../prolog/evaluacion_rondas').
:- discontiguous observar/2.

definicion(ciclo, [ciclo([canton,provincia,canton])]).
definicion(doble_rol, [doble_rol(precio,dimension,medida)]).
definicion(padre_multiple, [padre_multiple(parroquia,canton,provincia)]).
definicion(medida_en_jerarquia, [medida_en_jerarquia(area)]).
definicion(columna_desconocida, [columna_desconocida(columna_inventada)]).
definicion(jerarquia_no_funcional, [jerarquia_no_funcional(dia,mes),jerarquia_no_funcional(mes,anio)]).
definicion(jerarquia_funcional, []).
definicion(ruta_directa, [canton]).
definicion(ruta_recursiva, [canton,provincia]).
definicion(ruta_sin_salida, sin_camino).
definicion(entrada_variable, rechazada).
definicion(entrada_rol_invalido, rechazada).
definicion(entrada_otro_dataset, rechazada).
definicion(entrada_directiva, rechazada).
definicion(entrada_sintaxis, rechazada).
definicion(entrada_valida, [rol(area,medida)]).
definicion(lista_base, []).
definicion(lista_recursiva, 2).
definicion(correccion_historial, [agregado-rol(area,medida),retirado-rol(area,dimension)]).
definicion(sin_etiquetas, error_explicito).
definicion(metricas_conjuntos, correcto).
definicion(linea_base_12_roles, 12).

limpiar_prueba(D) :-
    retractall_desc(D,_),
    retractall_historial(D,_,_,_).

cargar_prueba(D,Hs) :-
    limpiar_prueba(D),
    forall(member(H,Hs),assert_desc(D,H)).

con_hechos(D, Hs, Goal) :-
    setup_call_cleanup(cargar_prueba(D,Hs), Goal, limpiar_prueba(D)).

observar(ciclo,O) :-
    con_hechos(t,[pertenece_a(canton,provincia),pertenece_a(provincia,canton)],
               contradicciones(t,O)).
observar(doble_rol,O) :-
    con_hechos(t,[rol(precio,medida),rol(precio,dimension)],contradicciones(t,O)).
observar(padre_multiple,O) :-
    con_hechos(t,[pertenece_a(parroquia,canton),pertenece_a(parroquia,provincia)],
               contradicciones(t,O)).
observar(medida_en_jerarquia,O) :-
    con_hechos(t,[rol(area,medida),pertenece_a(area,provincia)],contradicciones(t,O)).
observar(columna_desconocida,O) :-
    con_hechos(dataset_ec_practica,[rol(columna_inventada,atributo)],
               contradicciones(dataset_ec_practica,O)).
observar(jerarquia_no_funcional,O) :-
    con_hechos(dataset_ec_practica,[pertenece_a(dia,mes),pertenece_a(mes,anio)],
               contradicciones(dataset_ec_practica,O)).
observar(jerarquia_funcional,O) :-
    con_hechos(dataset_ec_practica,[pertenece_a(dpa_parroq,dpa_canton),pertenece_a(dpa_canton,dpa_provin)],
               contradicciones(dataset_ec_practica,O)).
observar(ruta_directa,O) :-
    con_hechos(t,[pertenece_a(parroquia,canton)],
               once(ruta(t,parroquia,canton,[parroquia],O))).
observar(ruta_recursiva,O) :-
    con_hechos(t,[pertenece_a(parroquia,canton),pertenece_a(canton,provincia)],
               once(ruta(t,parroquia,provincia,[parroquia],O))).
observar(ruta_sin_salida,O) :-
    con_hechos(t,[pertenece_a(parroquia,canton),pertenece_a(canton,parroquia)],
               (ruta(t,parroquia,provincia,[parroquia],_) -> O=camino ; O=sin_camino)).

entrada_invalida(Texto, O) :-
    setup_call_cleanup(open_string(Texto,S),
        catch((leer_terminos(S,t,_) -> O=aceptada ; O=fallo),
              error(_,_), O=rechazada),
        close(S)).
observar(entrada_variable,O) :- entrada_invalida("hecho(t, rol(X, medida)).",O).
observar(entrada_rol_invalido,O) :- entrada_invalida("hecho(t, rol(area, otro)).",O).
observar(entrada_otro_dataset,O) :- entrada_invalida("hecho(otro, rol(area, medida)).",O).
observar(entrada_directiva,O) :- entrada_invalida(":- writeln(no_ejecutar).",O).
observar(entrada_sintaxis,O) :- entrada_invalida("hecho(t, rol(area, medida).",O).
observar(entrada_valida,O) :-
    setup_call_cleanup(open_string("hecho(t,rol(area,medida)).",S),
                       leer_terminos(S,t,O), close(S)).
observar(lista_base,O) :- explicar_todas([],O).
observar(lista_recursiva,O) :-
    explicar_todas([ciclo([a,b,a]),doble_rol(area,dimension,medida)],L),
    length(L,O).
observar(correccion_historial,O) :-
    con_hechos(t,[rol(area,dimension)],
        (aplicar_correccion(t,1,[rol(area,dimension)],[rol(area,medida)]),
         findall(A-H,historial(t,1,A,H),L),sort(L,O))).
observar(sin_etiquetas,O) :-
    retractall(oro(t_sin_etiquetas,_)),
    catch((exactitud(t_sin_etiquetas,_,_,_) -> O=sin_error ; O=fallo),
          error(existence_error(etiquetas_oro,t_sin_etiquetas),_),O=error_explicito).
observar(metricas_conjuntos,O) :-
    setup_call_cleanup(
        (retractall(oro(t_metrica,_)),assertz(oro(t_metrica,a)),assertz(oro(t_metrica,b))),
        (exactitud_hechos(t_metrica,[a,a,c],P,R,F),
         (P=:=0.5,R=:=0.5,F=:=0.5 -> O=correcto ; O=metricas(P,R,F))),
        retractall(oro(t_metrica,_))).
observar(linea_base_12_roles,O) :-
    linea_base(dataset_ec,Hs),
    findall(C,member(rol(C,_),Hs),Cs),
    length(Cs,O).

caso_prueba(Id, Esperado, Obtenido, Ok) :-
    definicion(Id,Esperado),
    catch((once(observar(Id,O)) -> Obtenido=O ; Obtenido=fallo),
          E,Obtenido=error(E)),
    (Esperado == Obtenido -> Ok=true ; Ok=false).
