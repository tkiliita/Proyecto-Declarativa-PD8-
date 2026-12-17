# Evidencias del video de PD8

[Video completo en YouTube](https://youtu.be/VrP56GQXrfM) · [Consultas reproducibles](GUION_FINAL.md) · [Tabla 1 del artículo](../articulo/articulo.pdf#page=5)

Se cotejaron la narración y las pantallas del archivo `Video_Proyecto_PD8_Mejorado.mp4` (4:45, 1920 × 1080, 30 fps). Los intervalos son aproximados. El enlace de cada fila abre el inicio de la explicación.

| Tiempo | Evidencia | Qué observar |
|---|---|---|
| [1:46–2:07](https://youtu.be/VrP56GQXrfM?t=106) | Recursividad en [`explicar_todas/2`](../prolog/reglas.pl#L79-L82) | El intérprete muestra la consulta y las dos explicaciones. La voz describe la lista vacía y la llamada sobre el resto. |
| [2:26–3:11](https://youtu.be/VrP56GQXrfM?t=146) | [Aprendizaje persistente](../prolog/aprendizaje.pl#L8-L27) | El historial registra dos retiros y la aplicación recupera la información al abrirse otra vez. |
| [3:12–3:23](https://youtu.be/VrP56GQXrfM?t=192) | Recursividad en [`ruta/5`](../prolog/reglas.pl#L10-L16) | El camino desde la parroquia pasa por el cantón y llega a la provincia. |
| [3:23–3:31](https://youtu.be/VrP56GQXrfM?t=203) | [Negación por fallo](../prolog/reglas.pl#L15) | `\+ memberchk(B, Vis)` impide repetir un nodo intermedio. |
| [3:31–3:45](https://youtu.be/VrP56GQXrfM?t=211) | [Backtracking](GUION_FINAL.md#L39) | Se piden soluciones sucesivas para las siete dimensiones. |
| [3:47–3:55](https://youtu.be/VrP56GQXrfM?t=227) | [Unificación](GUION_FINAL.md#L40) | Al fijar `area_ha` se obtiene `R = medida`. |
| [3:55–4:01](https://youtu.be/VrP56GQXrfM?t=235) | [Consultas multidireccionales](GUION_FINAL.md#L40-L41) | Al fijar `medida` se obtiene `C = area_ha`, visible al final del intervalo. |
| [4:03–4:11](https://youtu.be/VrP56GQXrfM?t=243) | [Segundo orden](../prolog/reglas.pl#L57-L59) | `findall/3` reúne las soluciones y `sort/2` las ordena y elimina duplicados. |

**Cómo leer las rondas.** La toma de 4:10 vuelve a mostrar las dos contradicciones que corresponden a la ronda 0. Para verlas en el intérprete, ejecuta la consulta antes de cargar la ronda 1. Después de la corrección se obtiene `Cs = []`.

[Resultados desde 4:12](https://youtu.be/VrP56GQXrfM?t=252) · El F1 de V2 pasa de 86,67 % a 92,86 % e iguala la línea base. Las 24 pruebas mencionadas corresponden a V2. Las otras 22 evalúan la versión anterior.
