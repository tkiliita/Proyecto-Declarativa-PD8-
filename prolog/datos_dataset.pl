% Generado desde dataset.xlsx por datos/preparar_dataset.py.
% Cada hecho refleja un encabezado observado en el archivo original.
columna_dataset(dataset_ec, anio_report).
columna_dataset(dataset_ec, anio).
columna_dataset(dataset_ec, mes).
columna_dataset(dataset_ec, dia).
columna_dataset(dataset_ec, dpa_provin).
columna_dataset(dataset_ec, dpa_despro).
columna_dataset(dataset_ec, dpa_canton).
columna_dataset(dataset_ec, dpa_descan).
columna_dataset(dataset_ec, dpa_parroq).
columna_dataset(dataset_ec, dpa_despar).
columna_dataset(dataset_ec, descrip_1).
columna_dataset(dataset_ec, area_ha).

% La práctica utiliza el mismo esquema, con un ID separado.
columna_dataset(dataset_ec_practica, C) :- columna_dataset(dataset_ec, C).
