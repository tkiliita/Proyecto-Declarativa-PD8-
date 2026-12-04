# Segunda etapa: etiquetas, línea base, evaluación y pruebas

**Apoyo formativo.** Los cálculos y casos de prueba están implementados, pero no se han ejecutado en SWI-Prolog en el entorno de preparación. No hay resultados de la IA, métricas calculadas ni figura ficticia.

## Archivos y decisiones

| Archivo | Función |
|---|---|
| pruebas/etiquetas.pl | Propuesta de 12 roles y dos jerarquías directas; comentarios enlazan a la auditoría. |
| pruebas/REVISION_ETIQUETAS.md | Aprobación manual del grupo antes del experimento. |
| datos/preparar_linea_base.py | Extrae tipos reales de las 75.376 filas y DF comprobadas, sin consultar etiquetas ni IA. |
| prolog/perfil_base.pl | Perfil obtenido del Excel y CSV de jerarquías. |
| prolog/linea_base.pl | Línea base sin IA: nombres temporales/códigos geográficos → dimensión; otro campo numérico → medida; resto → atributo; aristas geográficas inmediatas si DF verificada. |
| prolog/evaluacion.pl | Precisión, exhaustividad y F1 de conjuntos sin duplicados; error si no hay referencia. |
| prolog/evaluacion_rondas.pl | Métricas, verdaderos positivos, falsos positivos y falsos negativos; conteo de alertas de los cinco tipos. |
| prolog/evaluacion_cli.pl | Puente para medir base y cada ronda en directorios aislados; bloquea referencias sin aprobar. |
| pruebas/evaluar_experimento.py | Lee reproducción de rondas reales, genera CSV y PNG después de evaluar. |
| pruebas/casos.pl, pruebas/pruebas.pl, pruebas/casos_cli.pl | 20 casos definidos: cinco contradicciones; recursividad y listas; rechazo de entradas inválidas; métricas y línea base. |
| pruebas/generar_casos_prueba.py | Añade persistencia tras reinicio y rechazo atómico; devuelve CSV con esperado, obtenido y resultado. |

## Por qué la línea base es justa

Es una regla reproducible, determinista, sin IA ni uso de oro/2. Utiliza la misma información de nombres, tipos y relaciones empíricas del Excel, y produce hechos en el mismo formato. Los códigos geográficos se ordenan por niveles 1, 2 y 3, y solo se añaden aristas entre niveles consecutivos con DF verificada. Los años, meses y días son dimensiones aunque numéricos. Se fija antes de ver resultados. No está diseñada para perder: puede alcanzar una puntuación alta; si supera la IA, se informa. La comparación experimental principal es ronda inicial frente a última ronda real.

## Cómo ejecutar (desde raíz)

1. Instalar Python, SWI-Prolog. Para regenerar perfil y gráficas: `python -m pip install openpyxl matplotlib`.
2. `python datos/verificar_jerarquia.py` — genera la auditoría CSV.
3. `python datos/preparar_linea_base.py` — regenera `prolog/perfil_base.pl`.
4. Revisar `pruebas/REVISION_ETIQUETAS.md` y aprobar `pruebas/etiquetas.pl` manualmente. No cambiar la referencia después de ver resultados.
5. `python pruebas/generar_casos_prueba.py` — ejecuta pruebas reales aisladas y produce `resultados/casos_prueba.csv`. Devuelve código distinto de cero si un caso falla. No se crea un CSV de casos aprobados sin ejecutar.
6. Para conocer la línea base de forma interactiva: `swipl prolog/cargar.pl`. Consultar `consult('prolog/linea_base.pl').` y `linea_base(dataset_ec,Hs).`.
7. Realizar las rondas mediante `ia/PROTOCOLO.md`. Guardar respuestas y registro originales.
8. `python pruebas/ejecutar_experimento.py --ultima-ronda N` — N es la última ronda realmente ejecutada, de 0 a 3. Genera una carpeta resultados/experimento_...
9. `python pruebas/evaluar_experimento.py --experimento resultados/experimento_YYYY...` — usar la ruta exacta que imprimió el paso anterior. Mide base y rondas observadas; escribe CSV dentro de la reproducción y en `resultados/metricas_por_ronda.csv`, y copia la figura en `articulo/figuras/f1_por_ronda.png`. Para pruebas exploratorias solo, añadir `--borrador` (los archivos llevan sufijo _borrador y no se deben citar como oficiales).

## Pendientes [COMPLETAR]

- Los tres deben aprobar las etiquetas, confirmar la semántica de ANIO_REPORT, DESCRIP_1 y AREA_HA, y documentar fuente/licencia.
- Resolver si padre_multiple es alerta o contradicción; no se modificó reglas.pl. Si se ajustan reglas, actualizar pruebas y repetir experimentos.
- Ejecutar SWI-Prolog en su equipo y corregir cualquier falla real. Python y el perfil se verificaron; no se pudieron ejecutar las pruebas Prolog porque falta el ejecutable.
- Guardar las respuestas reales de IA, realizar evaluación, usar cifras reales en artículo y preparar exposición.
- Registrar fechas, modelo, versión y prompts. Declarar honestamente la asistencia de IA y su verificación.
