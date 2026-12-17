# Evidencias de uso de IA — proyecto PD8

Este archivo acompaña el anexo del artículo. **No reemplaza los logs auténticos ni la revisión manual.** Los textos citados abajo se encuentran en la conversación del grupo con ChatGPT mantenida durante diciembre de 2026. Cuando estén disponibles, exporten el historial de la conversación y la conversación original de Claude y consérvenlos en el paquete de reproducción, sin editar.

## 0. Gemini: selección del dataset
- Herramienta: Gemini (Google), versión sin confirmar.
- Prompt exacto: `evidencia_ia/gemini_prompt.txt`, transcrito del mensaje de Ariel Serrano del 3 de diciembre de 2026.
- Salida: `evidencia_ia/gemini_salida.txt`, respuesta aportada por Ariel, preservando sus palabras y marcado.
- Modificación propia: el grupo eligió buscar en Datos Abiertos Ecuador y realizó una búsqueda mediante palabras clave como «divisiones politicas»; seleccionó el dataset de superficie de cobertura vegetal afectada por incendios forestales.
- Verificación: el recurso oficial fue identificado por Matthew; el Excel utilizado contiene 75.376 registros y 12 columnas. La auditoría encuentra 367 códigos parroquiales y 131 cantonales, con dependencias funcionales territoriales sin claves conflictivas.

## 1. Claude utilizado en el experimento
- **Herramienta declarada por Matthew:** Claude Sonnet 5.5, modo Medium. No se ha inspeccionado una captura del identificador exacto que muestre el proveedor.
- **Prompt inicial:** archivo `datos/entradas/prompt_dataset_ec.txt`, con el texto inicial «Describe el siguiente dataset como hechos Prolog. No uses herramientas»; a continuación se indican las dos formas de hecho, los 12 encabezados y una muestra de ocho filas. Se incluye una copia del archivo en `evidencia_ia/claude_prompt_ronda0_archivo.txt` y su contenido se reproduce en el anexo; no se dispone del historial para certificar que se pegó exactamente.
- **Salida ronda 0:** el grupo comunicó 16 hechos; entre ellos `pertenece_a(dia,mes)` y `pertenece_a(mes,anio)`.
- **Prompt de corrección:** el mensaje de Prolog `prompt_correccion(dataset_ec, Texto)`, basado en dos dependencias funcionales refutadas. Se incluye `evidencia_ia/claude_prompt_ronda1_reconstruido.txt`, reconstruido a partir de reglas.pl y las contradicciones comunicadas. Debe contrastarse con el texto exacto enviado.
- **Salida ronda 1:** el grupo comunicó 14 hechos, con esas dos aristas retiradas; `ronda1.json` reportó `agregados: []`.
- **Verificación comunicada:** V2 ronda 0 = 2 contradicciones y F1 0,8667; ronda 1 = 0 contradicciones y F1 0,9286; línea base = F1 0,9286. La última referencia seguía clasificando `anio_report` como atributo, mientras la salida IA le asignó dimensión.

## 2. ChatGPT como asistencia documental y técnica
En `evidencia_ia/chatgpt_prompts_documentados.txt` se guardan mensajes completos seleccionados de la conversación, no exhaustivos.
Prompts literales o extractos representativos aportados por Matthew y su relación con las salidas:

| Prompt o instrucción del grupo (fragmento literal) | Salida o apoyo producido | Control humano observable |
|---|---|---|
| «ahora haz el prgrama porfa» | Prototipo en Python y núcleo SWI-Prolog; archivos comprimidos | Grupo ejecutó el proyecto localmente |
| «Falta PARTE 1. EXPERIMENTO (bucle IA + reglas, hasta 3 rondas)» y requerimientos detallados para jerarquías, métricas y evidencias | Scripts de auditoría, pruebas, protocolo de rondas y líneas base | Grupo aprobó después las etiquetas oro |
| «SE APRUEBA!» | Autorización para la regla V2 sobre dependencias refutadas, solicitada con diff | Matthew ejecutó V2 y comunicó resultados reales |
| «Casos ejecutados: 24 \| aprobados: 24» (salida de PowerShell comunicada por Matthew) | Validación de los casos del sistema | Se reportó ejecución local; aquí no se atribuye su ejecución a ChatGPT |
| «Ronda 0: 16 hechos, 2 contradicciones»; «Ronda 1: 14 hechos, 0 contradicciones» (salida comunicada) | Medición del ciclo V2, guardado en carpeta con manifiestos | Comparación con el oro y lectura del JSON real |
| «ok ahora genera el articulo cientifico tomate tut tiempo y and comprabando todo» | Borrador del artículo LNCS, tablas, referencias y figura de arquitectura | Revisar bibliografía y autoría antes de entregar |
| «ahora solo dame el entregable del proyecto que solo tenga lo del ejercicio porfa» | ZIP depurado para reproducción | Se advirtió sobre la necesidad de conservar los prompts y respuestas originales |
| «aqui esta los links del repositorio y del video ahora lo que faltaria es la justificacion del uso de la ia...» | El presente anexo y archivo de evidencias | El grupo debe revisar y validar su exactitud |

**Alcance real:** estas interacciones sirvieron para generar parte del código y del manuscrito. No se presenta ese trabajo como desarrollo exclusivamente manual. Según la rúbrica suministrada, el curso limita la IA a apoyo formativo; por ello corresponde a los integrantes verificar, reelaborar autónomamente lo necesario y consultar al docente sobre la admisibilidad de dicho alcance.

## 3. Evidencias recuperadas del repositorio

El [registro de rondas](../ia/respuestas/registro.csv) enlaza los archivos recuperados del commit `0c57045` con las copias de hechos usadas por Prolog. Los [JSON de la ejecución de V2](../resultados/historico_v2/) contienen las dos listas de hechos y los cambios. La [verificación del paquete](../ENTREGA_Y_VERIFICACION.md) explica el cotejo. Los archivos disponibles permiten comprobar la consistencia de los hechos. El texto exacto que recibió Claude y la versión del modelo requieren el historial original.

## 4. Enlaces y revisiones posteriores

[Repositorio del grupo](https://github.com/tkiliita/Proyecto-Declarativa-PD8-) · [Video en YouTube](https://youtu.be/VrP56GQXrfM)

El 16/12/2026 el grupo documentó el uso de ChatGPT para revisar la rúbrica, ampliar la explicación declarativa del artículo y proponer un guion de defensa.

En la preparación para GitHub se utilizó Codex (OpenAI). El pedido incluyó el fragmento «esto es basicamente lo que estoy haciendo porfa revisa todo y me das que tengo que subir a github preferiblemente como si lo estuviera subiendo de nuevo desde 0» y el mensaje «ESTE ES EL VIDEO» con el MP4.

Codex cotejó los archivos y los tiempos del video, reprodujo las pruebas y métricas, recuperó evidencias del repositorio y editó el manuscrito, la tabla, su generador y la documentación. El trabajo conservó el código de la aplicación, el motor Prolog, las etiquetas y los datos. No se generaron respuestas experimentales adicionales.

Los tres integrantes deben verificar la declaración, completar otros usos reales y comprobar la admisibilidad de la asistencia según las condiciones del curso. La revisión técnica no certifica la autoría ni reemplaza esa comprobación.
