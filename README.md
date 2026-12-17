# PD8 · Validación de descripciones de datos con Prolog

**Universidad del Azuay · Programación Declarativa**  
Matthew Feijoo · Ariel Serrano · Abby Román

[Artículo PDF](articulo/articulo.pdf) · [LaTeX](articulo/articulo.tex) · [Video de 4:45](https://youtu.be/VrP56GQXrfM) · [Ocho evidencias del video](demo/MINUTAJES_VIDEO_FINAL.md) · [Pruebas y verificación](ENTREGA_Y_VERIFICACION.md)

## 1. Objetivo

¿Cómo detectar una relación equivocada en una descripción generada por IA? Un mismo número de día aparece en varios meses. Por eso el día por sí solo no determina el mes. PD8 encuentra este tipo de contradicción en un conjunto de 75.376 registros sobre incendios forestales en Ecuador.

SWI-Prolog valida roles y jerarquías, explica las alertas y conserva la descripción y su historial. Python y Tkinter proporcionan la interfaz. Las rondas archivadas permiten repetir el experimento sin credenciales ni llamadas a servicios de IA.

**Resultado de V2** · Tras retirar dos relaciones temporales, las alertas bajan de 2 a 0 y F1 sube de 86,67 % a 92,86 %. Se iguala la línea base. El rol de `anio_report` sigue sin coincidir con la referencia.

## 2. Instalación y ejecución

Instala [Python](https://www.python.org/downloads/) con Tkinter y [SWI-Prolog](https://www.swi-prolog.org/Download.html). Añade ambos al PATH. Abre la carpeta que contiene `app.py` en una terminal.

```bash
python -m pip install -r requirements.txt
python app.py
```

Para repetir las pruebas y comparar las métricas, ejecuta `python reproducir.py`. En Windows puedes sustituir `python` por `py -3`. En Linux suele usarse `python3` con el paquete `python3-tk`.

| Entorno de la revisión | Versión |
|---|---|
| SWI-Prolog | 9.2.9 |
| Python y Tk | 3.12.14 y 9.0 |
| openpyxl y matplotlib | 3.1.5 y 3.10.8 |

[Versiones y procedencia](VERSIONES.md) · [Cómo compilar el artículo](articulo/LEEME_compilar.md)

## 3. Datos originales y procedencia

Se incluye íntegramente el archivo entregado por el grupo:

    datos/originales/dataset.xlsx

Tamaño: 3.428.778 bytes (aprox. 3,43 MB), hoja Hoja1, 75.376 registros no vacíos y 12 columnas.
SHA-256:

    6780f22f1dc54ba1bca6630f3231359475527970876d32e76ac5bc6c6a4fd4c2

Fuente: Ministerio del Ambiente, Agua y Transición Ecológica (MAATE), dataset de superficie de cobertura vegetal afectada por incendios forestales, portal Datos Abiertos Ecuador:
https://www.datosabiertos.gob.ec/dataset/superficie-de-cobertura-vegetal-afectada-por-incendios-forestales/resource/e2db8cda-8661-4fa1-9f7c-b52e8ef35579

El Excel está incluido en el repositorio. Consulta [la procedencia y la licencia](datos/fuentes.md) para conocer las limitaciones de la conversión del CSV a XLSX.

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

El [guion de la demostración](demo/GUION_FINAL.md) usa las rondas del artículo. El [ejemplo de práctica](demo/consultas_video.pl) usa datos simulados con otro identificador.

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
| articulo/ | Artículo PDF, fuente LNCS, figuras, anexo de IA y evidencias textuales |
| conocimiento/ | Ubicación de la base persistente; comienza vacía |
| reproducir.py | Ejecutor y cotejo de ambas versiones |
| requirements.txt, VERSIONES.md | Dependencias y versiones |
| ENTREGA_Y_VERIFICACION.md | Controles realizados sobre este paquete |

## 7. Alcance de la reproducción y trazabilidad
Cada ronda conserva los hechos usados por Prolog y el texto recuperado del [repositorio del grupo](https://github.com/tkiliita/Proyecto-Declarativa-PD8-). Los dos formatos contienen los mismos hechos una vez normalizados el orden y los espacios. El [registro de rondas](ia/respuestas/registro.csv) documenta la procedencia. La conversación original y el identificador del modelo siguen sin verificación independiente.

Para nuevas rondas consulta el [protocolo experimental](ia/PROTOCOLO.md). El [registro de uso de IA](articulo/EVIDENCIAS_DECLARACION_IA.md) complementa el anexo del artículo.
