# Instalación y versiones del entorno de reproducción

## Dependencias

- Python 3.10 o posterior (con Tkinter para la interfaz).
- SWI-Prolog 9.x recomendado, instalado por separado y accesible desde PATH o desde su ruta habitual de Windows.
- `openpyxl`: auditoría del Excel y preparación de datos y línea base.
- `matplotlib`: generación de la figura F1 por ronda frente a línea base mediante `pruebas/evaluar_experimento.py`.

Desde la raíz del proyecto:

```powershell
python -m pip install -r requirements.txt
```

Si ya instalaron las librerías, no es necesario instalarlas otra vez.

## Registro de versiones reales para la entrega

Ejecutar los comandos en la misma computadora que produjo los resultados:

```powershell
python --version
swipl --version
python -m pip show openpyxl matplotlib
```

Registrar las versiones mostradas en el README y el artículo. No utilizar versiones supuestas.

Para guardar las versiones exactas de ambas dependencias en un archivo de texto adicional:

```powershell
python -c "import openpyxl, matplotlib; print('openpyxl=='+openpyxl.__version__); print('matplotlib=='+matplotlib.__version__)" | Out-File -Encoding utf8 requirements-versiones.txt
```

## Comprobación del grupo

Matthew informó que instaló Matplotlib, que las 22 pruebas pasaron y que la ejecución experimental generó una figura para la ronda 0. Los números exactos de precisión, exhaustividad y F1 deben tomarse de `resultados/metricas_por_ronda.csv`, no estimarse a partir de la imagen.
