# Diseño del sistema de consultas del Centro Horizonte
Propuesta para revisión del equipo · 1 de diciembre de 2026 · starter v0.3.0 · actualizado el 12/12 con la implementación final

## Problema y alcance
El Centro Horizonte recibe consultas que a veces pueden responderse con su documentación y otras veces requieren que las revise una persona. El prototipo lee cada consulta desde un archivo `.txt`, decide si puede responderse (`resolved`) o si debe derivarse a revisión humana (`needs_review`) usando solo `knowledge/knowledge_base.md`, y guarda el resultado en un archivo JSON indexado por identificador.

Límites:
- Solo usa las cinco secciones de la base: institucion, cursos, inscripciones, calendario y certificaciones.
- No responde con conocimiento general: lo que está fuera de la base se deriva como `fuera_de_alcance`.
- No realiza gestiones (reservar cupos, aprobar convenios, confirmar excepciones): esos pedidos se derivan.
- No envía respuestas a las personas: solo registra la decisión para que el equipo la revise.
- Es un prototipo local (Python + n8n en Docker + Gemini). Python valida el formato del JSON; que las fuentes respalden realmente la respuesta se revisa a mano.

## Recorrido de una consulta
Diagrama: [`Diagrama de flujo (1).png`](<evidencias/Diagrama de flujo (1).png>).

1. Al iniciar, Python 3.11+ carga el JSON local de resultados, indexado por identificador. Recorre en orden los .txt de las carpetas indicadas en `inbox_dir` (`inbox/` y `pruebas/inbox_adicional/`), los lee en UTF-8 y usa el nombre sin extensión como id. Omite las consultas ya finalizadas y envía id y question mediante call_n8n.
2. El webhook de n8n 2.46.5 recibe la consulta. El workflow lee /files/knowledge/knowledge_base.md del montaje de solo lectura y extrae su texto. Un nodo Code ordena las cinco secciones poniendo primero las relevantes para la pregunta y entrega a Gemini la pregunta y el documento completo.
3. Gemini (gemini-3.1-flash-lite), a través de un Basic LLM Chain, separa las preguntas, contrasta cada parte con el texto y propone la categoría principal, el estado, la respuesta o motivo y sus fuentes. El workflow devuelve el JSON al procesador. Se usa el documento completo porque las cinco secciones son breves y una misma consulta puede requerir dos de ellas.
4. Python valida y guarda después de cada archivo. La escritura usa un temporal en el mismo directorio y reemplazo atómico para conservar los resultados completos ante una interrupción. Los fallos técnicos quedan como `error` y se reintentan en la siguiente ejecución.

## Decisiones

### Contrato y clasificación
La respuesta del webhook contiene id, category, status, answer, reason y sources. Python comprueba la identidad de la consulta, los tipos, los campos obligatorios y sus combinaciones. Las categorías admitidas son institucion, cursos, inscripciones, horarios, calendario, certificaciones y fuera_de_alcance. La categoría describe el tema principal. Por ejemplo, una pregunta sobre la hora puede clasificarse como horarios y citar calendario.

Las fuentes válidas son institucion, cursos, inscripciones, calendario y certificaciones, sin duplicados. Para resolved se requiere texto de respuesta, al menos una fuente que sustente la respuesta y reason nulo. Para needs_review se requiere answer nulo y un motivo concreto; se citan las secciones pertinentes y se admite una lista vacía si el tema es ajeno a la base. La validación de Python detecta una fuente desconocida; para evaluar si una cita realmente respalda una afirmación, el equipo contrasta las respuestas con la sección citada.

### Ejemplos del starter
| Caso | Resultado esperado y fundamento |
|---|---|
| consulta_002, horario de Programación Inicial | resolved. La sección calendario confirma martes y jueves de 19:00 a 21:00, hora de Uruguay, para el grupo que comienza el 9 de marzo de 2027. |
| consulta_012, duración sin nombre del curso | needs_review. La sección cursos da duraciones distintas. El motivo debe precisar que falta identificar el curso. |
| consulta_009, edad de 17 años y cursos presenciales en enero | needs_review para toda la consulta, con answer nulo. La edad cumple el mínimo indicado en inscripciones, pero calendario no confirma la oferta presencial de enero. La ausencia de anuncio no demuestra una cancelación. |
| Webhook caído, timeout o JSON inválido | Python registra error con id y motivo técnico. Conserva los demás resultados y vuelve a intentar ese id en una ejecución posterior. |

Los estados resolved y needs_review son finales para el procesador. Una segunda ejecución los omite; una prueba con texto nuevo usa otro id. Si el JSON de resultados está corrupto, Python comunica el problema y detiene el procesamiento antes de sobrescribirlo.

### Alternativas consideradas
| Alternativa | Decisión | Motivo | Detalle |
|---|---|---|---|
| AI Agent con Code Tool o Basic LLM Chain con un nodo Code antes | Basic LLM Chain | Con el Agent, el modelo decide si llama al Code Tool; si no lo llama, la documentación no llega a Gemini. Con `Code → Basic LLM Chain` el contexto llega siempre y el flujo es determinista. | Bitácora 8/12 y 10/12; [`cambios_workflow_10_12.md`](evidencias/cambios_workflow_10_12.md) |
| Filtrar las secciones relevantes o enviar el documento completo | Documento completo, reordenado (`FILTRAR = false`) | Las secciones son breves y una consulta puede necesitar más de una; filtrar puede dejar afuera información necesaria. | Bitácora 8/12 y 10/12 |
| Structured Output Parser en n8n o validar el JSON en Python | Validar en Python | El procesador ya valida los seis campos, sus combinaciones y el ID, y registra como `error` cualquier respuesta que no cumpla el contrato, sin perder el estado. | `processor.py` (`validar_respuesta`); bitácora 8/12 |
| Solo reintento en n8n o reintento más pausa entre consultas | Ambos | El reintento reacciona al error 429 y la pausa en Python lo previene (límite de 15 pedidos por minuto). Con solo el reintento, la 016 seguía fallando. | Bitácora 12/12 |

## Organización del trabajo
Reparto propuesto al inicio: Franco implementa lectura, validación y persistencia; Isabel construye la integración Docker/n8n; Maxi prepara las instrucciones de Gemini y verifica la fundamentación. Para revisar entre pares, Isabel comprueba la recuperación de Python, Maxi sigue una consulta por el workflow y Franco contrasta respuestas con la base. Las pruebas posteriores cubrirían los doce casos públicos, tres adicionales y fallos técnicos.

Reparto real: Maxi implementó el procesador Python y sus pruebas; Isabel, el entorno y el workflow de n8n; Franco, el diagrama de flujo, los resultados esperados y la comparación. Las pruebas cubrieron los doce casos públicos, nueve casos adicionales (013 a 021) y fallos técnicos. El detalle está en la [bitácora](bitacora.md) y en [pruebas](pruebas.md).
## Actualización posterior a la implementación (12/12)
- El reparto real quedó así: Maxi implementó el procesador Python y sus pruebas; Isabel, el entorno y el workflow de n8n; Franco, el diagrama de flujo, los resultados esperados y la comparación. El detalle está en la [bitácora](bitacora.md).
- El workflow final usa un nodo Code que ordena las secciones de la base por relevancia y un Basic LLM Chain en lugar del AI Agent. Sigue enviando el documento completo, como se propuso en el paso 3.
- Las pruebas cubrieron los doce casos públicos, nueve casos adicionales (013 a 021) y fallos técnicos. Los resultados están en [pruebas](pruebas.md).
