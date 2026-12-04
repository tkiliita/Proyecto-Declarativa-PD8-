# Revisión del plan de trabajo PD8

Se contrastó la lista de pendientes con la consigna del proyecto y el ZIP del prototipo actualizado. Este documento es una auditoría y guía formativa, no una entrega final. No se modificó `reglas.pl` ni se inventaron respuestas/resultados.

## Parte 1 — experimento

| Requisito | Estado comprobado |
|---|---|
| Protocolo, registro de modelo, versión, fecha y prompt | Añadidos PROTOCOLO.md y registro.csv. |
| Ejecutor aislado de las rondas | Añadido el script de reproducción y su puente Prolog. Probado el rechazo por archivo faltante; ejecución con Prolog pendiente. |
| Rondas de IA reales | No existen: el registro y las carpetas están vacíos intencionalmente. |
| Verificación empírica de jerarquías y códigos | Ejecutada sobre las 75.376 filas no vacías; CSV incluido. |
| Decisión padre_multiple | Pendiente de aprobación por el grupo. No se cambió el código. |
| Dos recursividades propias | Ya existen ruta/5 y explicar_todas/2; deben demostrarlas en ejecución. |

### Hallazgos del Excel

Las comprobaciones se realizaron sobre las 75.376 filas; no se omitió ninguna por datos faltantes en las columnas examinadas. El archivo CSV distingue las claves que presentan distintos valores de destino y las filas asociadas a esas claves. **Filas en conflicto** no es número de filas que deban eliminarse.

| Dependencia o comprobación | Resultado |
|---|---|
| DPA_PARROQ -> DPA_CANTON | Sí: 367 códigos de parroquia distintos; ninguna clave conflictiva. |
| DPA_CANTON -> DPA_PROVIN | Sí: 131 códigos de cantón distintos; ninguna clave conflictiva. |
| DPA_PARROQ -> DPA_PROVIN | Sí: dependencia transitiva; sin conflictos. |
| Código -> nombre de provincia, cantón o parroquia | Sí para los tres. |
| DPA_PARROQ -> DESCRIP_1 | Sí: la descripción observada depende del código de parroquia. |
| Nombre de cantón -> código | No: BOLIVAR tiene dos códigos (196 filas asociadas). |
| Nombre de parroquia -> código | No: 13 nombres con varios códigos (5.298 filas asociadas). |
| DIA -> MES | No: 31 valores de día tienen varios meses (75.376 filas asociadas). |
| MES -> ANIO | No: 11 meses tienen varios años (74.866 filas asociadas). |
| (ANIO,MES,DIA) -> (ANIO,MES) -> ANIO | Sí, por construcción de las claves compuestas; la fecha es un agregado temporal válido. |
| Prefijo de cantón, prefijo de parroquia y formato 2/4/6 | Sí; 0 filas con discrepancias. |
| Validez de fechas | Sí; 0 fechas inválidas. |

Observaciones adicionales del Excel: ANIO_REPORT tiene un solo valor (2022 en todas las filas); AREA_HA tiene un solo valor (6,25 en todas las filas). Por ello ANIO -> ANIO_REPORT se satisface de forma trivial y no demuestra una jerarquía temporal conceptual. AREA_HA puede ser una medida por su unidad de hectáreas, aun siendo constante en este archivo; no se debe afirmar que agregarla es correcto sin confirmar la granularidad y los registros repetidos.

### Propuesta para padre_multiple (sin modificar reglas.pl)

Interpretar pertenece_a como relación entre niveles de agrupación, no cualquier dependencia funcional. Un mismo nivel puede tener dos ascendentes válidos. Ejemplo: DPA_PARROQ determina DPA_CANTON y DPA_PROVIN; provincia es un ancestro transitivo de parroquia. Esto NO es por sí mismo una contradicción. Si el modelo exige únicamente aristas directas, el enlace directo parroquia -> provincia es redundante: advertencia. Si los padres pertenecen a jerarquías diferentes, también puede ser válido.

Clasificar como contradicción solo cuando exista una incompatibilidad expresamente definida (p.ej. una arista geográfica en dirección prohibida según niveles confirmados, un ciclo, o un padre alternativo que contradice la dependencia comprobada en el modelo semántico). La DF empírica no basta por sí sola para certificar relaciones jerárquicas; la semántica y la decisión de representar aristas directas deben documentarse.

**Decisión del grupo:** mantener padre_multiple como alerta conservadora, o separar advertencias de contradicciones con un diff revisado antes de correr el experimento. Si se separa, adaptar explicación, interfaz, métricas y pruebas. En la versión actual sigue apareciendo en contradicciones/2; NO se debe describir como detección perfecta.

### Ajustes metodológicos

- La respuesta original se conserva en TXT si incluye Markdown, y se prepara un PL de solo términos sin cambiar los hechos. Exigir que toda respuesta original sea un PL ejecutable entra en conflicto con la obligación de preservar la salida literal.
- «Hasta tres rondas» permite detenerse si ya no hay alertas. Se especifica la última ronda real; falta de una ronda esperada es error, no un resultado.
- La reproducción empieza con una base vacía aislada. Copiar una base que ya contiene las rondas finales podría contaminar la ronda inicial.
- El registro incluye conteo antes y después, prompt, modelo, versión visible y fecha; para ronda 0 el conteo anterior no aplica.

## Parte 2 — evaluación y pruebas

| Requisito | Estado comprobado |
|---|---|
| Etiquetas oro/2 | El archivo actual está vacío salvo comentarios. El grupo debe aprobar manualmente un modelo semántico. |
| Línea base sin IA | No implementada. |
| exactitud/4 | Existe, pero actualmente devuelve 0 si no hay oro/2, lo cual debe corregirse antes de evaluar. |
| Evaluación e historial por ronda | El nuevo ejecutor registra hechos, alertas y cambios. Falta cálculo de métricas por ronda y tipo de error. |
| Pruebas | Hay tests originales de ciclo, doble rol, corrección y una prueba de integración. Requieren ampliación para los cinco tipos de alertas y ejecución real. |
| CSV de métricas, casos y PNG F1 | Pendientes: no se deben fabricar ni generar a partir del ejemplo de práctica. |
| Consultas para video | Añadidas en demo/consultas_video.pl, pendientes de ejecución. |

### Etiquetas y línea base: recomendaciones

- Proponer inicialmente códigos de provincia/cantón/parroquia como dimensiones identificadoras, y sus nombres como atributos descriptivos o dimensiones según la convención del grupo. No se debe transformar código -> nombre en una jerarquía de agrupación automáticamente; la relación suele ser descriptiva.
- Proponer ANIO, MES y DIA como dimensiones temporales; ANIO_REPORT como atributo o dimensión de reporte (confirmar su significado), DESCRIP_1 como atributo categórico o dimensión según las consultas previstas, AREA_HA como medida de superficie. Estas son hipótesis por revisar, no etiquetas certificadas.
- Las etiquetas deben contener exactamente un rol por cada una de las 12 columnas y fijar si se permiten enlaces transitivos, aristas directas o relaciones entre atributos. Documentar qué relaciones se excluyen. No etiquetar DIA -> MES o MES -> ANIO por los nombres de columnas.
- El grupo debe acordar la referencia oro antes de observar resultados IA. Si hay discrepancias, resolverlas con evidencia y guardar el criterio.
- Una línea base determinista y sencilla (por nombre/tipo de dato y jerarquías por niveles de códigos comprobados) es adecuada si es independiente de las etiquetas, está fija antes del experimento y usa el mismo vocabulario. Tipo numérico no implica medida: ANIO/MES/DIA son contraejemplos. No usar todas las DF como jerarquías.
- Comparar los conjuntos de hechos por igualdad; deduplicar. Precisión = TP/(TP+FP); exhaustividad = TP/(TP+FN); F1 = 2PR/(P+R). Con cero etiquetas de referencia debe producirse un error explícito. Si hay etiquetas pero no hechos propuestos, reportar P=R=F1=0 según convención documentada. Comparar base sin IA, ronda 0 y última real.
- Separar conteos de alertas y métricas semánticas. Cero alertas no garantiza exactitud perfecta, por ejemplo, una descripción que omite columnas puede no activar reglas.
- Para pruebas de reinicio, usar dos procesos SWI-Prolog separados en un directorio temporal. No basta con consultar dos veces en el mismo proceso.
- Para gráficos y CSV, incluir solo las rondas observadas; no rellenar rondas no ejecutadas.

## Parte 3 — artículo

El artículo actual es un esqueleto. La lista coincide con la estructura pedida en las instrucciones Word, sección 5.2; no hay un archivo claude.md en el ZIP. El documento oficial exige relacionar el aporte con KORI aunque la explicación inicial haya omitido ese contexto.

- Formato: clase oficial Springer LNCS, 6–8 páginas incluidas referencias; anexo de IA fuera del conteo. Resumen 150–250 palabras y 4–6 palabras clave. Título/resumen inglés se recomienda en la consigna.
- El profesor pide que el texto técnico sea de autoría del grupo; usar IA como apoyo formativo y de depuración. No es apropiado entregar un artículo generado completamente por IA.
- Para conclusiones, usar exclusivamente resultados reales de las rondas y las etiquetas aprobadas; dejar pendientes las cifras faltantes.
- Las 10 referencias certificadas deben ser fuentes arbitradas/libros académicos con DOI o ISBN verificado y todas citadas en el texto. La documentación SWI-Prolog por sí sola no cuenta dentro de las diez. No se han agregado referencias no verificadas.
- La tabla de evidencia debe indicar archivo:línea, uso y minuto real del video; actualizar líneas después de ajustar código. Referencias actuales: ruta/5 en reglas.pl:10–16; explicar_todas/2 en reglas.pl:70–73; unificación de desc/2 y contradiccion/2 en reglas.pl:25–43; backtracking en contradiccion/2, reglas.pl:25–49; negación por fallo en reglas.pl:15 y 49; findall/3 en reglas.pl:51–53; aprendizaje en aprendizaje.pl:8–27, 57–64. Minutos [COMPLETAR tras grabar].
- Lectura declarativa de ruta/5: existe camino desde A a Meta si hay arista directa o un vecino B no visitado, distinto de Meta, que tiene ruta a Meta. Lectura operacional: intenta el caso directo, después selecciona relaciones, comprueba restricciones, acumula visitados y busca recursivamente; backtracking explora alternativas. Explicar con sus propios ejemplos.
- Declaración de IA: puede dejarse el encabezado como borrador, pero **no en blanco al entregar**. Debe declarar herramienta, prompt, salida, cambios propios y verificación, incluido el kit y apoyos posteriores.
- Faltan ll​ncs.cls, bibliografía, resultados y figuras; existe pdflatex en el entorno, pero no la clase oficial. No se pudo medir extensión real y no se afirma un número de páginas.

## Archivos y reproducción de esta revisión

Creados: datos/verificar_jerarquia.py, resultados/jerarquia_verificada.csv, ia/PROTOCOLO.md, ia/respuestas/registro.csv, carpetas ronda0 a ronda3, prolog/experimento_cli.pl, pruebas/ejecutar_experimento.py, demo/consultas_video.pl y este informe. 
Modificados: README.md (enlace a protocolo y auditoría). Sin cambios en reglas.pl.

Comandos desde raíz del proyecto:
- `python -m pip install openpyxl` (si hace falta para la auditoría Excel).
- `python datos/verificar_jerarquia.py`: produce resultados/jerarquia_verificada.csv con DF y prefijos.
- `python pruebas/ejecutar_experimento.py --ultima-ronda 0`: actualmente se detiene con mensaje «Faltan respuestas reales obligatorias». Tras guardar archivos reales y disponer de SWI-Prolog, usar la última ronda realmente ejecutada; genera una carpeta de resultados con hechos, contradicciones e historial.
- `swipl prolog/cargar.pl`: cargar motor y practicar con las consultas comentadas en demo/consultas_video.pl.

## Pendientes [COMPLETAR]

- Procedencia oficial, licencia y significado de las columnas; confirmar permiso de publicación.
- Decisión sobre padre_multiple y convención de roles/aristas.
- Etiquetas aprobadas por el grupo.
- Respuestas reales, registro de modelo y prompts.
- Ejecutar SWI-Prolog y validar toda la reproducción; SWI-Prolog no está disponible en el entorno de auditoría.
- Línea base, evaluador por ronda, ampliación y ejecución de pruebas, métricas y F1.
- Artículo LNCS escrito y verificado por el grupo, referencias certificadas, enlaces y minuta real del video.
- Declaración completa del uso de IA.

## Actualización posterior
La etapa siguiente incorporó borrador de etiquetas, línea base, evaluadores y casos de prueba. Consulte ETAPA_2_EVALUACION.md para el estado actual de esos archivos. Los resultados Prolog todavía deben ejecutarse en su equipo.
