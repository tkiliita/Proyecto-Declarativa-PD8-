# Revisión de PD8

## Comprobaciones realizadas

| Elemento | Resultado |
|---|---|
| [V1](resultados/verificacion/casos_v1.csv) | 22 de 22 pruebas aprobadas. La respuesta inicial contiene 16 hechos y las reglas V1 emiten 0 alertas. |
| [V2](resultados/verificacion/casos_v2.csv) | 24 de 24 pruebas aprobadas. De 16 hechos y 2 alertas se pasa a 14 hechos y 0 alertas. |
| Métricas | `python reproducir.py` cotejó los CSV de ambas versiones. Precisión y F1 subieron 11,61 y 6,19 puntos porcentuales, respectivamente. La exhaustividad permaneció en 0,9286. |
| Aplicación | Se llamó a `consultar_prolog` para ambas rondas y luego se consultó el estado en otro proceso. Se conservaron 14 hechos y 18 entradas del historial, 16 altas y 2 retiros. |
| Datos | El SHA-256 del archivo Excel coincide con [la ficha de procedencia](datos/fuentes.md). Se auditaron 75.376 registros y 12 columnas. Se reprodujeron la muestra, el perfil, el mensaje inicial, el catálogo, la línea base, las dependencias refutadas y la auditoría. |
| Artículo | pdfLaTeX con clase LNCS. Ocho páginas con referencias y seis de anexo. La tabla 1 incluye ocho enlaces temporales. |
| Video | La imagen y el audio del MP4 respaldan los [ocho intervalos](demo/MINUTAJES_VIDEO_FINAL.md). El cierre menciona las 24 pruebas de V2. |

El motor, la interfaz, los hechos experimentales, las etiquetas, el Excel y las métricas entregadas se conservan. Se actualizó el generador de la tabla del artículo. Las pruebas en Linux permiten comprobar el funcionamiento de la integración Python–Prolog. El arranque por doble clic en Windows queda fuera de esa comprobación.

## Procedencia de las rondas

Los [registros históricos de V2](resultados/historico_v2/) se recuperaron del [commit del grupo](https://github.com/tkiliita/Proyecto-Declarativa-PD8-/tree/0c570458afbfec47b372258d4df1b74b8a14adf5/resultados/experimento_v2_20261203T193310826642Z). Incluyen los JSON de ambas rondas y su manifiesto original. El manifiesto histórico describe la ejecución de entonces. Para comprobar la entrega actual usa `MANIFIESTO_SHA256.txt`.

Los archivos `dataset_ec_original.txt` se recuperaron del mismo commit. En la ronda 0 el archivo tenía la extensión doble `.txt.txt`. Sus conjuntos de hechos coinciden con los archivos Prolog y los JSON al ignorar el orden y los espacios. Con finales de línea CRLF y un salto final, los textos recuperados reproducen los hashes históricos de las respuestas. Los archivos `.pl` de esta entrega incluyen comentarios y tienen sus propias huellas.

## Repetir las comprobaciones

En una copia recién extraída con las dependencias del [README](README.md), ejecuta desde la raíz lo siguiente. El primer comando está disponible en Linux y Git Bash.

```bash
sha256sum -c MANIFIESTO_SHA256.txt
python reproducir.py
python articulo/evidencia_recibida/verificar_cifras.py
```

El manifiesto cubre todos los archivos distribuidos salvo el propio manifiesto. Compruébalo antes de repetir el experimento, porque la ejecución regenera datos derivados y una figura.

## Revisión de los autores

- Verificar sin iniciar sesión que [YouTube](https://youtu.be/VrP56GQXrfM) reproduce el mismo montaje de 4:45 y que el PDF abre desde GitHub después de publicar.
- Contrastar el [anexo de IA](articulo/EVIDENCIAS_DECLARACION_IA.md) con los intercambios reales y las condiciones del curso. Quedan sin confirmar el identificador exacto del modelo y el historial de Claude.
- Comprobar las [referencias](articulo/referencias_verificacion.md) y documentar la conversión del CSV oficial al Excel si se recupera el registro.
