# Versión 2 — comprobación empírica de jerarquías

El grupo aprobó incorporar una regla de jerarquía no funcional el 03/12/2026, según la confirmación comunicada por Matthew. Se conserva la versión 1 y su experimento original. Esta es una **extensión exploratoria posterior a la observación de los errores de V1**, no una evaluación independiente.

## Qué cambia
- El generador `datos/preparar_dependencias_refutadas.py` lee `resultados/jerarquia_verificada.csv` y genera todas las dependencias simples refutadas con filas completas.
- La regla `jerarquia_no_funcional(H,P)` se activa cuando el hecho propone una arista de agrupación simple cuya dependencia funcional hija→padre fue refutada.
- No se consulta oro/2, no se modifica la referencia aprobada, no se clasifican como falsas dependencias no investigadas y no se modifica padre_multiple.
- Se añaden dos casos (negativo y positivo) al conjunto previo; se esperan 24 casos totales, pendientes de ejecutar con SWI-Prolog.
- El rol de anio_report puede seguir discrepando de las etiquetas. No lo forzamos a partir de la referencia oro.
- La comparación V2 reutiliza la ronda 0 original intacta, y el mensaje de corrección de V2 se envía a la **misma conversación original**. No se presenta V2 como si las reglas hubieran sido fijadas antes de la primera evaluación.

## Pasos

1. Cerrar la interfaz, aplicar este parche y volver a abrir el programa.
2. Ejecutar `python pruebas/generar_casos_prueba.py`. Debería generar `resultados/casos_prueba_v2.csv`. El CSV V1 no se reemplaza.
3. Ejecutar `python pruebas/ejecutar_experimento.py --ultima-ronda 0`. Debe crear otra carpeta `resultados/experimento_v2_...`. Dado el contenido de la ronda 0 comunicado por Matthew, esperamos que V2 encuentre dos jerarquías no funcionales; comprobar la salida real.
4. Abrir la interfaz. Cargar `ia/respuestas/ronda0/dataset_ec.pl` (ID dataset_ec, ronda 0). Analizar y copiar el mensaje que genera Prolog en Corrección. Guardar ese mensaje literal en `ia/respuestas/ronda1/prompt.txt`.
5. Enviar el mensaje a la misma conversación de IA usada inicialmente, conservando modelo y versión en lo posible. Guardar la respuesta literal en `ia/respuestas/ronda1/dataset_ec_original.txt` y los hechos sin cambiar en `ia/respuestas/ronda1/dataset_ec.pl`. Actualizar registro.csv: ronda 1, prompt, modelo, fecha, alertas antes/después y observación «V2 exploratoria; reglas ampliadas tras V1».
6. Pegar/cargar los hechos de ronda 1, elegir ronda 1 y analizar. Si hay cero alertas, parar; si quedan alertas, continuar hasta un máximo de tres correcciones. No provocar errores ni fabricar respuestas.
7. Volver a correr `python pruebas/ejecutar_experimento.py --ultima-ronda N`, donde N sea la última ronda ejecutada (1, 2 o 3). Se genera una carpeta nueva. El manifiesto contiene hashes de código y respuestas.
8. Ejecutar `python pruebas/evaluar_experimento.py --experimento resultados/experimento_v2_...`, usando exactamente el nombre que mostró la terminal. La gráfica será `articulo/figuras/f1_por_ronda_v2.png` y las métricas `resultados/metricas_por_ronda_v2.csv`. Conservar `metricas_por_ronda.csv` y la gráfica V1.

## Evidencia y límites
El Excel contiene 75.376 filas completas. DIA → MES presenta 31 claves conflictivas; MES → ANIO presenta 11. La regla contrasta el criterio de jerarquía funcional solo para los pares investigados. Un acierto estructural no garantiza semántica correcta ni cobertura total. No ha sido posible ejecutar SWI-Prolog en el entorno de preparación del parche; los resultados esperados se deben verificar localmente. Las reglas de V1 y el registro experimental original se conservan.

Si se desea volver a reproducir V1, usar la copia del proyecto original o restaurar los archivos de respaldo en una copia aparte, nunca borrar los resultados.
