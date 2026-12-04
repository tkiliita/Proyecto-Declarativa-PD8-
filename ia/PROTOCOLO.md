# Protocolo de PD8 — experimento reproducible

**Antes de comenzar:** confirmen fuente/licencia del Excel, revisen las etiquetas de referencia sin ver las respuestas de la IA y fijen el modelo, la versión visible y las reglas. No cambien las reglas durante una misma ejecución. La descripción correcta no se debe enviar a la IA.

1. Abran una conversación nueva para este dataset. Mantengan esa misma conversación durante todas sus rondas. Si repiten el experimento con otra IA o dataset, abran otra conversación y otro conjunto de resultados.
2. Ronda 0: copien exactamente `datos/entradas/prompt_dataset_ec.txt` en la conversación. Guarden el prompt y la respuesta original sin editar: `ia/respuestas/ronda0/prompt.txt` y `ia/respuestas/ronda0/dataset_ec_original.txt`. Si la salida original es exclusivamente hechos Prolog, copien sus bytes tal cual también a `dataset_ec.pl`. Si incluye texto o delimitadores Markdown, preserven la salida original y preparen un archivo `dataset_ec.pl` que contenga únicamente los hechos emitidos, sin corregir ningún hecho ni completar omisiones. Registren esta extracción en observaciones. No ejecuten código arbitrario de la IA.
3. Carguen `dataset_ec.pl` en la aplicación (ID `dataset_ec`, ronda 0) o en SWI-Prolog con `reemplazar(dataset_ec,0,'ia/respuestas/ronda0/dataset_ec.pl').`. Consulten `contradicciones(dataset_ec,Cs).` y anoten el resultado.
4. Si hay contradicciones, generen `prompt_correccion(dataset_ec,T), write(T).` o copien el texto de la pestaña Corrección. Guarden ese mensaje exacto como prompt de ronda 1 y envíenlo a la misma conversación de IA. Guarden la respuesta original y los hechos extraídos en `ia/respuestas/ronda1/`, siguiendo el paso 2. Carguen la descripción completa con ronda 1.
5. Repitan para rondas 2 y 3 solamente si corresponde. El protocolo fija como criterio de parada: cero alertas bajo las reglas vigentes o tres correcciones, lo que ocurra primero. Si la respuesta no puede parsearse, registren el incidente; no la sustituyan por una respuesta ficticia.
6. Completen una línea en `ia/respuestas/registro.csv` por ronda ejecutada. Fecha/hora con zona de Ecuador; modelo y versión exactamente como se muestran (si la versión no está expuesta, escriban «no visible»). Ronda 0 no tiene contradicciones anteriores: dejar el campo anterior vacío. Añadan las obtenidas después y el archivo de prompt.
7. Antes de publicar, revisen que no se hayan añadido resultados falsos ni extraído datos que no tengan autorización para compartir. No utilicen `demo/` como respuesta experimental.

## Reproducción

Desde la raíz: `python pruebas/ejecutar_experimento.py --ultima-ronda N`, reemplazando N por la última ronda realmente ejecutada (0, 1, 2 o 3). El script reutiliza reemplazar/3 y guarda hechos, contradicciones e historial en una carpeta de resultados nueva. Parte de una base vacía aislada para evitar contaminación de la práctica. Si falta un archivo obligatorio, se detiene. No genera respuestas de IA ni métricas ficticias.

El grupo debe decidir y documentar la regla padre_multiple antes del experimento. Una alerta no equivale a una certeza semántica: ver `README.md (sección 4)`.
