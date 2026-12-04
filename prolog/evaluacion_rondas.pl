% Evalúa la descripción vigente, con las mismas métricas para base y rondas.
% Cargar con cargar.pl y etiquetas.pl; usar solo en una base aislada si
% se desea aplicar la línea base como descripción.
:- consult(linea_base).

tipo_alerta(ciclo).
tipo_alerta(doble_rol).
tipo_alerta(padre_multiple).
tipo_alerta(medida_en_jerarquia).
tipo_alerta(columna_desconocida).
tipo_alerta(jerarquia_no_funcional).

contar_tipo(Tipo, Alertas, N) :-
    findall(A, (member(A,Alertas),functor(A,Tipo,_)), Coinciden),
    length(Coinciden,N).

evaluar_estado(D, Informe) :-
    exactitud(D,P,R,F1),
    findall(H,desc(D,H),H0),sort(H0,Hs),length(Hs,N),
    findall(H,oro(D,H),O0),sort(O0,Os),length(Os,NO),
    ord_intersection(Hs,Os,Inter), length(Inter,TP),
    FP is N-TP, FN is NO-TP,
    contradicciones(D, Alertas), length(Alertas,NA),
    contar_tipo(ciclo,Alertas,Ciclo),
    contar_tipo(doble_rol,Alertas,Doble),
    contar_tipo(padre_multiple,Alertas,Padre),
    contar_tipo(medida_en_jerarquia,Alertas,Medida),
    contar_tipo(columna_desconocida,Alertas,Desconocida),
    contar_tipo(jerarquia_no_funcional,Alertas,NoFuncional),
    Informe = _{precision:P, exhaustividad:R, f1:F1, hechos:N, oro:NO,
        tp:TP, fp:FP, fn:FN, contradicciones:NA, ciclo:Ciclo,
        doble_rol:Doble, padre_multiple:Padre,
        medida_en_jerarquia:Medida, columna_desconocida:Desconocida,
        jerarquia_no_funcional:NoFuncional}.
