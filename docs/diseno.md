# Diseño del sistema de consultas del Centro Horizonte
Propuesta para revisión del equipo · 1 de diciembre de 2026 · starter v0.3.0

## Recorrido de una consulta
1. Al iniciar, Python 3.11+ carga el JSON local de resultados, indexado por identificador. Recorre los .txt de inbox/ en orden, los lee en UTF-8 y usa el nombre sin extensión como id. Envía id y question mediante call_n8n.
2. El webhook de n8n 2.46.5 recibe la consulta. El workflow lee /files/knowledge/knowledge_base.md del montaje de solo lectura y extrae su texto. Entrega a Gemini la pregunta y las cinco secciones identificadas.
3. Gemini (gemini-3.5-flash-lite) separa las preguntas, contrasta cada parte con el texto y propone la categoría principal, el estado, la respuesta o motivo y sus fuentes. El workflow devuelve el JSON al procesador. Se usa el documento completo porque las cinco secciones son breves y una misma consulta puede requerir dos de ellas.
4. Python valida y guarda después de cada archivo. La escritura propuesta usa un temporal en el mismo directorio y reemplazo atómico para conservar los resultados completos ante una interrupción. La revisión humana queda registrada localmente.

## Contrato y clasificación
La respuesta del webhook contiene id, category, status, answer, reason y sources. Python comprueba la identidad de la consulta, los tipos, los campos obligatorios y sus combinaciones. Las categorías admitidas son institucion, cursos, inscripciones, horarios, calendario, certificaciones y fuera_de_alcance. La categoría describe el tema principal. Por ejemplo, una pregunta sobre la hora puede clasificarse como horarios y citar calendario.

Las fuentes válidas son institucion, cursos, inscripciones, calendario y certificaciones, sin duplicados. Para resolved se requiere texto de respuesta, al menos una fuente que sustente la respuesta y reason nulo. Para needs_review se requiere answer nulo y un motivo concreto; se citan las secciones pertinentes y se admite una lista vacía si el tema es ajeno a la base. La validación de Python detecta una fuente desconocida; para evaluar si una cita realmente respalda una afirmación, el equipo contrastará las respuestas con la sección citada.

## Decisiones y ejemplos del starter
| Caso | Resultado esperado y fundamento |
|---|---|
| consulta_002, horario de Programación Inicial | resolved. La sección calendario confirma martes y jueves de 19:00 a 21:00, hora de Uruguay, para el grupo que comienza el 9 de marzo de 2027. |
| consulta_012, duración sin nombre del curso | needs_review. La sección cursos da duraciones distintas. El motivo debe precisar que falta identificar el curso. |
| consulta_009, edad de 17 años y cursos presenciales en enero | needs_review para toda la consulta, con answer nulo. La edad cumple el mínimo indicado en inscripciones, pero calendario no confirma la oferta presencial de enero. La ausencia de anuncio no demuestra una cancelación. |
| Webhook caído, timeout o JSON inválido | Python registra error con id y motivo técnico. Conserva los demás resultados y vuelve a intentar ese id en una ejecución posterior. |

Los estados resolved y needs_review son finales para el procesador. Una segunda ejecución los omite; una prueba con texto nuevo usa otro id. Si el JSON de resultados está corrupto, Python comunica el problema y detiene el procesamiento antes de sobrescribirlo.

## Organización y verificación
Reparto propuesto: Franco implementa lectura, validación y persistencia; Balam construye la integración Docker/n8n; Maxi prepara las instrucciones de Gemini y verifica la fundamentación. Para revisar entre pares, Balam comprueba la recuperación de Python, Maxi sigue una consulta por el workflow y Franco contrasta respuestas con la base. Las pruebas posteriores cubrirán los doce casos públicos, tres adicionales y fallos técnicos. Estos ejemplos describen expectativas previas a la implementación.
