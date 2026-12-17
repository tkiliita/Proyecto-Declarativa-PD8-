# Compilar el artículo PD8

[PDF](articulo.pdf) · [Fuente principal](articulo.tex) · [Anexo](anexo_ia.tex) · [Evidencias de IA](EVIDENCIAS_DECLARACION_IA.md)

El PDF distribuido tiene ocho páginas de artículo con referencias y seis de anexo. Incluye la clase Springer LNCS del proyecto sin modificar.

### Overleaf

Crea un proyecto vacío, sube el contenido de `articulo/` con sus subcarpetas, selecciona `articulo.tex` como archivo principal y compila con pdfLaTeX. La tabla de evidencias y las figuras ya están incluidas.

### Compilación local

Con TeX Live o MiKTeX, ejecuta desde la raíz del proyecto los comandos siguientes. El primer comando recalcula las líneas de código en la tabla. Solo necesitas Python para ese paso.

```bash
python articulo/generar_tabla_evidencia.py
cd articulo
pdflatex -interaction=nonstopmode -halt-on-error articulo.tex
pdflatex -interaction=nonstopmode -halt-on-error articulo.tex
pdflatex -interaction=nonstopmode -halt-on-error articulo.tex
```

Si cambian el video, revisa los tiempos en el generador y en [la guía del video](../demo/MINUTAJES_VIDEO_FINAL.md). Si cambian las consultas de `demo/GUION_FINAL.md`, regenera la tabla y revisa las referencias. Recompilar puede cambiar la huella del PDF.
