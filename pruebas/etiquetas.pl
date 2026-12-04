% Referencia aprobada por el grupo (confirmación comunicada el 03/12/2026).
% Evidencia: resultados/jerarquia_verificada.csv (75.376 filas).
% Convención propuesta: un rol por columna; jerarquías de códigos DIRECTAS.
% Las dependencias funcionales sustentan relaciones, pero no prueban por sí solas
% la semántica. Los nombres se modelan como atributos descriptivos de los códigos.
% Etiquetas conservadas sin cambios respecto de la propuesta aprobada.
referencia_aprobada(dataset_ec, si).

oro(dataset_ec, rol(anio_report, atributo)). % Constante 2022; ANIO -> ANIO_REPORT se cumple trivialmente; confirmar significado de reporte.
oro(dataset_ec, rol(anio, dimension)). % Parte de clave de fecha; 10 valores de año; auditoría fecha_valida=SI.
oro(dataset_ec, rol(mes, dimension)). % Parte de fecha; MES -> ANIO=NO, no medida ni jerarquía aislada.
oro(dataset_ec, rol(dia, dimension)). % Parte de fecha; DIA -> MES=NO, no medida ni jerarquía aislada.
oro(dataset_ec, rol(dpa_provin, dimension)). % 18 claves distintas; DPA_CANTON -> DPA_PROVIN=SI, nivel superior.
oro(dataset_ec, rol(dpa_despro, atributo)). % DPA_PROVIN -> DPA_DESPRO=SI; nombre descriptivo del código.
oro(dataset_ec, rol(dpa_canton, dimension)). % 131 claves; DPA_PARROQ -> DPA_CANTON y DPA_CANTON -> DPA_PROVIN=SI.
oro(dataset_ec, rol(dpa_descan, atributo)). % DPA_CANTON -> DPA_DESCAN=SI; el nombre BOLIVAR es ambiguo.
oro(dataset_ec, rol(dpa_parroq, dimension)). % 367 claves; DPA_PARROQ -> DPA_CANTON=SI.
oro(dataset_ec, rol(dpa_despar, atributo)). % DPA_PARROQ -> DPA_DESPAR=SI; 13 nombres de parroquia ambiguos.
oro(dataset_ec, rol(descrip_1, atributo)). % DPA_PARROQ -> DESCRIP_1=SI; clase descriptiva asociada a la parroquia.
oro(dataset_ec, rol(area_ha, medida)). % Unidad de superficie en hectáreas; 6.25 constante; rol no implica sumabilidad.

% Solo aristas inmediatas del modelo geográfico, con evidencia empírica.
oro(dataset_ec, pertenece_a(dpa_parroq, dpa_canton)). % DF SI; 367 claves sin conflicto; prefijo parroquia/cantón correcto.
oro(dataset_ec, pertenece_a(dpa_canton, dpa_provin)). % DF SI; 131 claves sin conflicto; prefijo cantón/provincia correcto.
% DPA_PARROQ -> DPA_PROVIN es deducible transitivamente, no arista directa.
% DIA -> MES y MES -> ANIO no son DF; se necesitarían claves compuestas.
% No se incluyen códigos -> nombres como pertenece_a (son atributos).
