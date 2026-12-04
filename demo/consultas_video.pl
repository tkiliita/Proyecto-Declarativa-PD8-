% Guion de consultas para practicar; no se ejecutan automaticamente.
% Abrir: swipl prolog/cargar.pl
% Primero cargar demo/dataset_ec_incorrecto.pl:
% ?- reemplazar(dataset_ec_practica,0,'demo/dataset_ec_incorrecto.pl').
%
% 1. Recursividad del dominio. Esperado: recorrido del ciclo de los codigos.
% ?- ruta(dataset_ec_practica,dpa_parroq,dpa_parroq,[dpa_parroq],Camino).
%
% 2. Recursividad sobre listas (caso base y recursivo):
% ?- contradicciones(dataset_ec_practica,Cs), explicar_todas(Cs,Ts).
% ?- explicar_todas([],Ts).
%
% 3. Unificacion y consultas multidireccionales con el mismo desc/2.
% ?- desc(dataset_ec_practica,rol(area_ha,Rol)).
% ?- desc(dataset_ec_practica,rol(Columna,medida)).
% Pulsar ; cuando se ofrezcan mas soluciones.
% ?- contradiccion(dataset_ec_practica,X).
%
% 4. Negacion por fallo y predicado de segundo orden.
% ?- \+ columna_dataset(dataset_ec_practica,columna_inventada).
% ?- findall(X,contradiccion(dataset_ec_practica,X),Lista).
% La lista anterior puede tener duplicados; contradicciones/2 los elimina.
%
% 5. Traza de ruta: pulsar Enter para avanzar Call/Exit/Redo/Fail.
% ?- trace.
% ?- ruta(dataset_ec_practica,dpa_parroq,dpa_parroq,[dpa_parroq],Camino).
% ?- notrace.
%
% 6. Aprendizaje (ejemplo simulado, no experimento) y persistencia:
% ?- reemplazar(dataset_ec_practica,1,'demo/dataset_ec_corregido.pl').
% ?- historial(dataset_ec_practica,1,A,H).
% ?- halt.
% Abrir de nuevo swipl prolog/cargar.pl y consultar:
% ?- desc(dataset_ec_practica,H).
% ?- contradicciones(dataset_ec_practica,Cs).
%
% Para el video final, sustituir por el dataset_ec y sus respuestas reales,
% escoger consultas que efectivamente arrojen resultados y registrar minutos.
