% Generado desde resultados/jerarquia_verificada.csv; no usa etiquetas oro ni IA.
% Evidencia empírica: la columna hija no determina un único valor de la columna padre.
dependencia_refutada(dataset_ec, dia, mes).
dependencia_refutada(dataset_ec, dpa_descan, dpa_canton).
dependencia_refutada(dataset_ec, dpa_despar, dpa_parroq).
dependencia_refutada(dataset_ec, mes, anio).

% Las pruebas de práctica usan el mismo esquema.
dependencia_refutada(dataset_ec_practica, H, P) :- dependencia_refutada(dataset_ec, H, P).
