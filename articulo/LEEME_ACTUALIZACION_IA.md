# Versión con declaración de IA y enlaces

Se actualizaron los siguientes archivos:
- `articulo.tex`: enlaces del repositorio y video en notas al pie; anexo de declaración de uso de IA desarrollado con herramienta, prompts, salidas, cambios y pruebas.
- `anexo_ia.tex`: los cinco apartados de la rúbrica separados por Gemini, Claude y ChatGPT.
- `evidencia_ia/`: transcripciones Gemini y prompts ChatGPT documentados; copia del prompt de Claude y hechos vigentes, con prompt de corrección reconstruido y registro de procedencia.
- `EVIDENCIAS_DECLARACION_IA.md`: respaldo de fragmentos verificables de la conversación y advertencias sobre pruebas originales.
- `articulo.pdf`: compilado con la clase oficial LNCS sin modificar sus márgenes, 8 páginas incluyendo referencias **más 6 páginas de anexo**, que el docente excluye del conteo.

La rúbrica **prohíbe usar IA para generar la solución completa** y exige declarar todo el uso. Esta documentación no pretende legalizar ni ocultar el hecho de que ChatGPT ayudó a generar código y borradores del artículo. Los integrantes deben leerla y decidir con el docente qué partes deben rehacerse de manera autónoma. Eviten firmar una declaración que no represente fielmente lo sucedido.

### Qué falta confirmar antes de entregar
1. Que el modelo de Claude y su configuración fueron exactamente los mostrados por su interfaz, y los prompts/respuestas originales por ronda están conservados y anexados.
2. Si el grupo realizó más interacciones de IA fuera de esta conversación; añadirlas.
3. Si cada integrante revisó y modificó los textos y el código en las partes que le corresponden y cuáles cambios concretos hizo.
4. El acceso público al repositorio y video. No se pudo comprobar automáticamente con las herramientas disponibles; probar ambos enlaces en modo privado.
5. Los minutos reales del video en `tabla_evidencia.tex` (aún dicen `[COMPLETAR]`); no inventarlos. Después de grabar, sustituirlos y recompilar.
6. Las referencias y el último texto del artículo; la lista de `referencias_verificacion.md` requiere aprobación del grupo.

### Compilar en Overleaf
Subir la carpeta `articulo/` completa y usar `articulo.tex` como documento principal (pdfLaTeX).

### Compilar en la PC con TeX Live o MiKTeX
Desde la carpeta `articulo/`:
```
pdflatex -interaction=nonstopmode -halt-on-error articulo.tex
pdflatex -interaction=nonstopmode -halt-on-error articulo.tex
```

El PDF y el ZIP editables se ofrecen por separado para revisar la declaración antes de la entrega.
