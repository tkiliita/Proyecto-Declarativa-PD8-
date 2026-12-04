# Controles del paquete final

- Se comprobó el hash SHA-256 del Excel entregado por el grupo: coincide con el informado en datos/fuentes.md.
- Se ejecutaron con Python 3.12.16 y openpyxl 3.1.5 los cuatro scripts de preparación y auditoría del dataset. Los siete archivos regenerados (muestra, perfil, prompt, catálogo, perfil base, dependencias refutadas y CSV de auditoría) coinciden byte a byte con los de la versión previa. Resultado: 75.376 filas, 12 columnas, ocho filas de muestra, cuatro dependencias simples refutadas y consistencia de los códigos geográficos.
- Se comprobó que los hechos archivados dan TP/FP/FN = 13/3/1 en ronda 0 y 13/1/1 en ronda 1, por intersección independiente con las etiquetas aprobadas. El script articulo/evidencia_recibida/verificar_cifras.py validó las fórmulas de precisión, exhaustividad, F1 y sumas de alertas de ambos CSV comunicados. Esta comprobación no sustituye el motor Prolog.
- Se regeneró la tabla de archivo:línea del artículo sin diferencias.
- Se conservaron íntegros los archivos del motor V2; la variante V1 fue recuperada del paquete de evaluación anterior. El ejecutor automático crea una copia aislada y coteja las métricas de cada versión.
- Se comprobó la sintaxis de los programas Python y que reproducir.py informa de forma explícita cuando no encuentra SWI-Prolog. En este entorno no se dispone de SWI-Prolog; no se afirma una nueva ejecución del motor ni de los 46 casos. Los resultados 22/22 y 24/24 proceden de ejecuciones reportadas por el grupo. Para repetirlos, instalar SWI-Prolog según el README y ejecutar python reproducir.py.
- Los prompts y salidas disponibles se identifican por su procedencia. No se fabricaron nuevas rondas ni se etiquetaron las copias de hechos como respuestas originales de Claude.
