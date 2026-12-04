# PD8 — Paquete de reproducción
**Universidad del Azuay · Programación Declarativa**  
**Autores:** Matthew Feijoo · Ariel Serrano · Abby Román  
**Tema:** corrección de descripciones de datasets generadas por IA mediante reglas Prolog.

## 1. Objetivo
SWI-Prolog representa roles de columnas y relaciones de pertenencia, detecta contradicciones, genera mensajes de corrección y conserva un historial persistente. Python/Tkinter actúa como interfaz; el motor lógico y las métricas están en Prolog. El paquete permite repetir el experimento del artículo con los conjuntos de hechos archivados, sin acceder a servicios externos de IA.

- Repositorio: https://github.com/tkiliita/Proyecto-Declarativa-PD8-
- Video: https://youtu.be/efH-8an8xvw

## 2. Software y versiones
| Software | Versión |
|---|---|
| SWI-Prolog | 10.1.13 (Windows, 64 bits, observado en el equipo del grupo) |
| Python | 3.12.16 en el entorno de revisión de la preparación del Excel; compatible con Python 3.10+ con Tkinter |
| openpyxl | 3.1.5 |
| matplotlib | 3.10.8 |
| Tk | 9.0 en entorno de revisión; Tkinter incluido con Python en Windows |
| Claude | Sonnet 5.5, configuración Medium (identificación comunicada por el grupo, 03/12/2026) |
| Gemini / ChatGPT | Versiones exactas no confirmadas; véase anexo de IA |
| LaTeX | pdfLaTeX y clase Springer LNCS incluida (solo para compilar el artículo) |

Las versiones de Python y librerías presentes durante las ejecuciones originales del grupo no fueron registradas; aquí se fijan versiones del entorno de revisión, no se les atribuyen retrospectivamente. Véase VERSIONES.md.

Instalar [Python](https://www.python.org/downloads/) con Tkinter y [SWI-Prolog](https://www.swi-prolog.org/Download.html), preferentemente agregar ambos al PATH. La interfaz también localiza SWI-Prolog en su carpeta habitual de Windows si no está en PATH.

Descomprimir el ZIP, abrir una terminal en la carpeta que contiene README.md y ejecutar:

    python -m pip install -r requirements.txt

Si en Windows el comando python no funciona, usar py -3 en lugar de python. En Linux sustituir por python3 e instalar Tkinter si no está presente.

## 3. Datos originales y procedencia

Se incluye íntegramente el archivo entregado por el grupo:

    datos/originales/dataset.xlsx

Tamaño: 3.428.778 bytes (aprox. 3,43 MB), hoja Hoja1, 75.376 registros no vacíos y 12 columnas.
SHA-256:

    6780f22f1dc54ba1bca6630f3231359475527970876d32e76ac5bc6c6a4fd4c2

Fuente: Ministerio del Ambiente, Agua y Transición Ecológica (MAATE), dataset de superficie de cobertura vegetal afectada por incendios forestales, portal Datos Abiertos Ecuador:
https://www.datosabiertos.gob.ec/dataset/superficie-de-cobertura-vegetal-afectada-por-incendios-forestales/resource/e2db8cda-8661-4fa1-9f7c-b52e8ef35579

El Excel está dentro del ZIP: no es necesaria una descarga externa del dataset. Si el campus impone un límite inferior al tamaño del ZIP, se tendrá que alojar el archivo en Drive/OneDrive y actualizar su enlace. Atribución y licencia publicadas se documentan en datos/fuentes.md. Se usa el XLSX recibido; no se afirma identidad byte a byte con el CSV del portal.

## 4. Reproducción automática del experimento
Desde la raíz del ZIP descomprimido, una vez instalados los requisitos:

    python reproducir.py

El script realiza, en orden, la preparación del dataset y del catálogo, la auditoría empírica de dependencias, la preparación de la línea base y las dependencias refutadas. Ejecuta V1 (22 pruebas, ronda 0) en una copia temporal y V2 (24 pruebas, rondas 0 y 1) con las reglas principales. Los scripts Prolog comienzan en bases aisladas y vacías. No alteran conocimiento/aprendido.db de la interfaz ni generan respuestas sintéticas. El ejecutor coteja los resultados recién calculados con los CSV de métricas comunicadas, y se detiene con error si detecta diferencias.

Para repetir una única condición:

    python reproducir.py --version v1
    python reproducir.py --version v2

Cada ejecución produce nuevas carpetas bajo resultados/:
- reproduccion_v1_FECHA/: hechos, alertas, historial, métricas, figura y casos V1.
- experimento_v2_FECHA/: hechos, alertas, historial, manifiesto de reglas y respuestas, base aislada, métricas y figura V2.
- casos_prueba_v2.csv y metricas_por_ronda_v2.csv: resultados de la ejecución V2 más reciente.
- articulo/figuras/f1_por_ronda_v2.png: figura regenerada; cifras equivalentes, posible variación visual por versiones de software.

Los CSV con sufijo _comunicadas y las dos figuras bajo resultados/figuras_comunicadas/ se conservan como evidencia de resultados previos. No son resultados generados por el nuevo script.

### Resultados esperados — mismos hechos archivados y reglas

| Condición | Ronda | Hechos | Contradicciones | Precisión | Exhaustividad | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Línea base V1/V2 | — | 14 | 0 | 0,9286 | 0,9286 | 0,9286 |
| IA + reglas V1 | 0 | 16 | 0 | 0,8125 | 0,9286 | 0,8667 |
| IA + reglas V2 | 0 | 16 | 2 | 0,8125 | 0,9286 | 0,8667 |
| IA + reglas V2 | 1 | 14 | 0 | 0,9286 | 0,9286 | 0,9286 |

V2 detecta las relaciones pertenece_a(dia,mes) y pertenece_a(mes,anio) porque están refutadas por la auditoría; la ronda 1 las retira, sin incorporar otros hechos. Persiste el rol incorrecto de anio_report respecto de la referencia. La V2 es exploratoria: la regla se añadió tras observar la V1, sin modificar el oro. Padre múltiple se conserva como alerta en este modelo de jerarquía geográfica inmediata de padre único; para jerarquías alternativas o no estrictas debe tratarse como advertencia y analizarse con contexto. No se simulan rondas 2/3.

### Pasos individuales de V2
Si se prefiere ejecutar manualmente:

    python datos/preparar_dataset.py
    python datos/verificar_jerarquia.py
    python datos/preparar_linea_base.py
    python datos/preparar_dependencias_refutadas.py
    python pruebas/generar_casos_prueba.py
    python pruebas/ejecutar_experimento.py --ultima-ronda 1

El último comando imprime la ruta de la carpeta de reproducción nueva. Copiarla exactamente, entre comillas cuando contenga espacios, en el siguiente comando (sustituyendo FECHA por la ruta impresa):

    python pruebas/evaluar_experimento.py --experimento "resultados/experimento_v2_FECHA"

La evaluación genera precisión, exhaustividad, F1, TP/FP/FN, contradicciones por tipo, CSV y gráfico. Para V1 usar el comando automático de arriba, que instala la variante original en una copia temporal.

## 5. Ejecutar la aplicación
En Windows, doble clic en iniciar_windows.bat. En cualquier plataforma:

    python app.py

1. Mantener ID dataset_ec y seleccionar ronda 0. Abrir ia/respuestas/ronda0/dataset_ec.pl y pulsar **Cargar y analizar con Prolog**. Resultado esperado: 16 hechos y 2 contradicciones.
2. Ver el mensaje en la pestaña Corrección. Seleccionar ronda 1, abrir ia/respuestas/ronda1/dataset_ec.pl y analizar. Resultado esperado: 14 hechos, 0 contradicciones.
3. Revisar Historial, cerrar y abrir la app y pulsar **Consultar lo guardado**. El programa crea conocimiento/aprendido.db y conserva descripción e historial.

Consultas directas desde SWI-Prolog (ejecutar en la raíz):

    swipl -q -s prolog/cargar.pl

En Windows sin PATH, desde PowerShell:

    & "C:\Program Files\swipl\bin\swipl.exe" -q -s prolog/cargar.pl

Dentro de SWI-Prolog:

    reemplazar(dataset_ec,0,'ia/respuestas/ronda0/dataset_ec.pl').
    contradicciones(dataset_ec, Cs).
    prompt_correccion(dataset_ec,T),write(T).
    reemplazar(dataset_ec,1,'ia/respuestas/ronda1/dataset_ec.pl').
    contradicciones(dataset_ec, Cs).
    ruta(dataset_ec,dpa_parroq,dpa_provin,[dpa_parroq],Camino).
    desc(dataset_ec,rol(area_ha,Rol)).
    halt.

Las consultas adicionales y la traza están en demo/consultas_video.pl. Los fixtures de demo/ representan práctica y pruebas, no salidas experimentales de Claude.

## 6. Contenido

| Ruta | Contenido |
|---|---|
| app.py, iniciar_windows.bat | Aplicación |
| prolog/ | Núcleo declarativo, aprendizaje persistente, reglas V2, línea base y evaluación |
| versiones/v1/ | Variante original V1, para reproducción aislada |
| datos/ | Excel, fuente, muestras, perfil y preparación/auditoría |
| ia/ | Plantillas, protocolo, rondas archivadas y registro de procedencia |
| pruebas/ | Etiquetas aprobadas, pruebas y evaluación |
| demo/ | Consultas de evidencia y ejemplos de práctica |
| resultados/ | Auditoría y métricas previas, figuras reportadas, destino de reproducciones |
| articulo/ | Fuente LNCS, figuras, anexo de IA y evidencias textuales; compilar según LEEME_compilar.md |
| conocimiento/ | Ubicación de la base persistente; comienza vacía |
| reproducir.py | Ejecutor y cotejo de ambas versiones |
| requirements.txt, VERSIONES.md | Dependencias y versiones |
| VERIFICACION_PAQUETE.md | Controles realizados sobre este paquete |

## 7. Alcance de la reproducción y trazabilidad
Las rondas incluidas son copias de los **hechos vigentes comunicados por los integrantes**, no transcripciones originales de las respuestas de Claude. El prompt inicial disponible se copió desde el archivo de entrada; el mensaje de corrección está identificado como reconstrucción del código y las dos alertas. Se pueden reproducir los resultados deterministas con esos mismos conjuntos de hechos, pero una nueva conversación con una IA podría generar otra descripción. Para realizar nuevas rondas consultar ia/PROTOCOLO.md; nunca sustituir respuestas faltantes con datos inventados. Los registros de Gemini, Claude y ChatGPT y su procedencia figuran en articulo/evidencia_ia/ y en el anexo. Se mantienen las advertencias de autoría y alcance del uso de IA del artículo. 
