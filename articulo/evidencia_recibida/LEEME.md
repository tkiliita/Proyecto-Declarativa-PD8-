# Transcripciones de resultados comunicados por Matthew

No son nuevos resultados ni sustituyen los CSV originales. Los valores de estos dos CSV se copiaron del texto de PowerShell proporcionado por el integrante. Se cotejaron las métricas durante la [reproducción](../../ENTREGA_Y_VERIFICACION.md). Las rutas con fecha identifican las ejecuciones históricas del grupo.

- V1: `resultados/experimento_20261203T185500005373Z`, 22/22 pruebas, 16 hechos, 0 alertas.
- V2: `resultados/experimento_v2_20261203T193310826642Z`, 24/24 pruebas, ronda 0 con 16 hechos/2 alertas y ronda 1 con 14 hechos/0 alertas.
- Ronda 1: historial comunicado sin agregados; retiró `pertenece_a(dia,mes)` y `pertenece_a(mes,anio)`.
- Auditoría: conservar `resultados/jerarquia_verificada.csv` original; 75.376 filas evaluadas.
- Las figuras V1/V2 son las imágenes originales entregadas en esta conversación.
- Las etiquetas oro fueron aprobadas por el grupo; aquí no se cambian.

## Verificar cifras
```powershell
python articulo/evidencia_recibida/verificar_cifras.py
```
Comprueba coherencia aritmética (no sustituye reejecutar Prolog con las respuestas originales).
