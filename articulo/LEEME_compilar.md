# Artículo PD8 — borrador para revisión del grupo

**Autores:** Matthew Feijoo, Ariel Serrano y Abby Román.

El manuscrito fue compilado con la clase oficial Springer LNCS 2.25 (03-09-2026) sin cambiar su geometría ni tipografía. El PDF tiene 8 páginas de artículo, referencias incluidas, más 6 páginas de anexo (no contabilizada por la rúbrica). El resumen en español contiene 158 palabras; hay 5 palabras clave, título/resumen en inglés, 10 referencias académicas con DOI/ISBN y una referencia adicional del dataset oficial.

**No entreguen este borrador sin revisarlo y adaptarlo ustedes tres.** Las instrucciones docentes limitan el uso de IA a fines formativos, exigen autoría propia y declarar toda intervención de IA. El anexo incluye la declaración de Gemini, Claude y ChatGPT, con los cinco apartados de la rúbrica. Incluye la interacción literal de Gemini aportada por Ariel y los archivos disponibles del experimento con Claude. Consulten también LEEME_ACTUALIZACION_IA.md y EVIDENCIAS_DECLARACION_IA.md; los tres autores deben revisarlo y completar cualquier intervención adicional. No se fabricaron rondas ni pruebas; los resultados corresponden a lo comunicado por Matthew y deben cotejarse con los archivos originales locales.

## Instalar en el proyecto existente

Extraigan el ZIP en la carpeta principal que contiene `app.py`, `README.md` e `iniciar_windows.bat`.
- Se actualizan únicamente documentos de `articulo/` y `datos/fuentes.md`.
- No reemplaza el motor Prolog, las respuestas, la base aprendida, las etiquetas aprobadas, las tablas de resultados ni el Excel.
- Hagan respaldo del artículo anterior si ya escribieron cambios propios.

## Compilar

**Overleaf:** crear un proyecto vacío, subir los archivos de la carpeta `articulo/` manteniendo `figuras/` y usando `articulo.tex` como documento principal. Seleccionar pdfLaTeX y pulsar Recompile. La clase oficial va incluida sin cambios. No necesitan ejecutar Python para compilar el PDF si ya está la matriz de evidencia y las figuras.

**Local:** instalar una distribución LaTeX (MiKTeX o TeX Live) y, desde PowerShell:
```powershell
cd articulo
pdflatex -interaction=nonstopmode -halt-on-error articulo.tex
pdflatex -interaction=nonstopmode -halt-on-error articulo.tex
```
El resultado es `articulo/articulo.pdf`. Renombrar la versión final a `PF_PD8_Feijoo_Roman_Serrano.pdf` una vez revisada. La clase oficial procede de https://link.springer.com/series/558/information-for-authors-and-editors.

## Reproducción de resultados y figuras

Desde la carpeta principal:

```powershell
python -m pip install openpyxl matplotlib
python --version
swipl --version
python -m pip show openpyxl matplotlib
python datos/verificar_jerarquia.py
python pruebas/generar_casos_prueba.py
python pruebas/ejecutar_experimento.py --ultima-ronda 1
# Sustituir el nombre por la carpeta NUEVA que imprime el comando anterior.
python pruebas/evaluar_experimento.py --experimento resultados/experimento_v2_FECHA
python articulo/generar_tabla_evidencia.py
python articulo/generar_diagrama.py
```

Esperado: 24/24 pruebas V2; ronda 0: 16 hechos / 2 contradicciones; ronda 1: 14 hechos / 0 contradicciones. F1 0,8667 -> 0,9286; línea base 0,9286. Si el código, resultados u oro cambian, actualicen el artículo de manera trazable y vuelvan a verificar el conteo de páginas. Repetir con las respuestas ya guardadas reproduce los hechos; generar respuestas nuevas puede producir resultados distintos.

La tabla de evidencia se genera leyendo los archivos reales del proyecto V2; insertar los minutajes en `tabla_evidencia.tex` después de grabar (regenerarla vuelve a poner los marcadores). El diagrama de arquitectura puede regenerarse con matplotlib. Las dos gráficas PNG vienen de las imágenes comunicadas por el grupo, no de experimentos nuevos.

## [COMPLETAR] antes de entregar

1. Cotejar los registros locales completos con `evidencia_recibida/`, las métricas, la figura y la auditoría. No copiar esta carpeta como si contuviera respuestas originales de Claude: contiene únicamente transcripciones para revisión.
2. Confirmar nombre y versión EXACTOS del modelo mostrados por Claude. Registrado según el grupo: Claude Sonnet 5.5, configuración Medium; si la versión exacta no está expuesta, indicarlo. Conservar fecha/hora y cada prompt y respuesta original por ronda en `ia/respuestas/`. Confirmar misma conversación.
3. Registrar las versiones reales de Python, SWI-Prolog, openpyxl y matplotlib en el README del paquete. No inventarlas.
4. Registrar fecha de descarga/conversión del Excel y comprobar licencia/procedencia; ver `datos/fuentes.md`.
5. Confirmar nombres completos y afiliación académica de los integrantes.
6. Verificar personalmente las once entradas de `referencias_verificacion.md` y marcar la columna correspondiente.
7. Verificar que los enlaces de GitHub y del video, ya incorporados en las notas al pie, sean accesibles para el docente; introducir minutos reales de evidencia para todos los predicados.
8. Revisar y aprobar el **anexo de declaración de IA**, ya redactado con Gemini para la búsqueda del dataset, Claude como objeto experimental y ChatGPT como herramienta de apoyo. Añadir cualquier otra intervención que haya ocurrido. Para cada intervención: herramienta/versión, prompt, salida obtenida, modificaciones propias, cómo se verificó y qué se conservó. No declarar que algo fue escrito o validado por el grupo si no ocurrió. Revisar sección 8 y restricciones de la asignatura; si existe una duda sobre las intervenciones permitidas, consultarla con el docente.
9. Revisar y reescribir el texto con la propia comprensión del grupo. Recompilar comprobando 6–8 páginas antes del anexo. El nombre final y los entregables deben cumplir el enunciado docente.

## Archivos
- `articulo.tex`, `llncs.cls`, `splncs04.bst`: manuscrito editable, clase y estilo oficial.
- `tabla_evidencia.tex`, `generar_tabla_evidencia.py`: tabla calculada desde V2.
- `figuras/`, `generar_diagrama.py`: diagrama y gráficas reales V1/V2.
- `referencias_verificacion.md`: enlaces de verificación de bibliografía.
- `evidencia_recibida/`: cifras transcritas del chat y verificación aritmética.
