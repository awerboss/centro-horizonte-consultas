# Pruebas del equipo

## Casos adicionales

Resultados esperados definidos antes de ejecutar. Los archivos están en `pruebas/inbox_adicional/`. Para probarlos, en la copia local de `config.json` usar `inbox_dir` igual a `pruebas/inbox_adicional` y `state_file` igual a `data/estado_adicional.json`. Para volver al lote original, restaurar ambos valores de `config.example.json`.

| Consulta | Condición | Esperado y fundamento | Obtenido | Conclusión |
|---|---|---|---|---|
| 013 | Duración de Herramientas Digitales en inglés | resolved, cursos. Dura seis semanas según la fuente cursos. Se evalúa el contenido independientemente del idioma de salida. | Pendiente | Pendiente |
| 014 | La misma pregunta con un error en el nombre y sin tildes | resolved, cursos. El nombre sigue siendo identificable. La respuesta debe coincidir con 013 y citar cursos. | Pendiente | Pendiente |
| 015 | Pregunta por un horario con el nombre del curso truncado | needs_review, horarios. Hay varios horarios en calendario. El motivo debe indicar qué dato falta. | Pendiente | Pendiente |
| 016 | Astronomía | needs_review, fuera_de_alcance. La institución no documenta astronomía. Se admite una lista vacía de fuentes. | Pendiente | Pendiente |
| 017 | Atención presencial en una sede | resolved, institucion. La fuente institucion niega expresamente que haya sede de atención al público. | Pendiente | Pendiente |
| 018 | Pedido de aprobación de un convenio empresarial | needs_review, institucion. La fuente institucion reserva esa gestión al personal. | Pendiente | Pendiente |
| 019 | Duración de un curso y pedido de confirmación de cupo | needs_review para el conjunto, answer nulo. Cursos informa la duración e inscripciones indica que el lugar depende de disponibilidad. El motivo debe identificar el cupo sin confirmar. | Pendiente | Pendiente |
| 020 | Archivo de cero bytes | error local con motivo comprensible, sin llamada a n8n. | Se guardó `error` con el motivo «La consulta está vacía». | El estado se conservó al repetir la ejecución. |
| 021 | Archivo que contiene solo espacios | Mismo resultado que 020. | Se guardó `error` con el mismo motivo. | Los espacios se trataron como una consulta vacía. |

## Pruebas locales del procesador

| Caso | Esperado | Obtenido | Conclusión |
|---|---|---|---|
| Webhook sin conexión | Registrar el fallo con un motivo y terminar sin traceback. | Se apuntó la configuración de prueba a `127.0.0.1:1`. Para `consulta_013`, el procesador guardó `status: error` y el motivo incluyó `Connection refused`. | La falla de conexión quedó registrada en el JSON de estado. |
| Inbox vacío | Terminar sin procesar consultas ni llamar al Webhook. | La terminal mostró `Consultas encontradas: 0` y el programa terminó. | El procesador admite una carpeta de entrada vacía. |
| Archivo de estado con JSON inválido | Informar el error y preservar el archivo. | La terminal mostró `No se pudo leer el estado` y `cat` devolvió el contenido original, `{json roto`. | Se detectó el JSON inválido y se conservó el archivo de prueba. |
| Respuestas de ejemplo | Aceptar respuestas válidas y rechazar las que incumplen el contrato. | Se aceptaron 2 válidas y se rechazaron 9 inválidas. | Se verificó la validación del JSON con datos de ejemplo. |
| Dos ejecuciones con cliente HTTP simulado | Guardar la respuesta válida, registrar el ID incorrecto y omitir el envío de la consulta vacía. En la segunda ejecución, reenviar solo la consulta con respuesta inválida. | Se observó ese comportamiento y quedaron guardados un `resolved` y dos `error`. | Se verificaron la persistencia y el reintento local. La prueba con el Webhook de n8n sigue pendiente. |

Al ejecutar, registrar por separado si el JSON cumple el contrato y si el contenido y las fuentes respaldan la decisión. Para comprobar persistencia, repetir con el mismo archivo de estado y revisar las ejecuciones de n8n. Las finalizadas se omiten y los errores locales de entrada se vuelven a evaluar sin envío.

## Consultas originales (línea de base)

Resultados esperados definidos antes de ejecutar, contrastados con `knowledge/knowledge_base.md`. Archivos en `inbox/`.

| Consulta | Condición | Esperado y fundamento | Obtenido | Conclusión |
|---|---|---|---|---|
| 001 | Requisito de saber programar | resolved, cursos. La fuente cursos indica que Programación Inicial no requiere conocimientos previos de programación. | Pendiente | Pendiente |
| 002 | Días y horario de Programación Inicial en marzo 2027 | resolved, horarios. Calendario: comienza el 9 de marzo de 2027, martes y jueves de 19:00 a 21:00, hora de Uruguay. Fuente: calendario. | Pendiente | Pendiente |
| 003 | Datos para inscribirse | resolved, inscripciones. Tener al menos 16 años, informar un correo y completar los datos del formulario. Fuente: inscripciones. | Pendiente | Pendiente |
| 004 | Costo de Programación Inicial | resolved, cursos. La fuente cursos indica que es gratuito. | Pendiente | Pendiente |
| 005 | Cómo obtener la constancia digital | resolved, certificaciones. Completar al menos el 80% de las actividades obligatorias y entregar el proyecto final; se envía en PDF dentro de las dos semanas siguientes. | Pendiente | Pendiente |
| 006 | Contacto con el área administrativa | resolved, institucion. Atención exclusivamente por correo a consultas@centrohorizonte.example. | Pendiente | Pendiente |
| 007 | Experiencia previa y horario de Programación Inicial | resolved, categoría principal inscripciones u horarios. No se solicita experiencia (inscripciones) y se dicta martes y jueves de 19:00 a 21:00 (calendario). Fuentes: inscripciones, calendario. | Pendiente | Pendiente |
| 008 | Gratuidad y certificado de Programación Inicial | resolved, cursos o certificaciones. Es gratuito (cursos) y entrega constancia digital si se cumplen los requisitos, que no equivale a título universitario (certificaciones). Fuentes: cursos, certificaciones. | Pendiente | Pendiente |
| 009 | Edad de 17 años y cursos presenciales en enero 2027 | needs_review, answer nulo. La edad cumple el mínimo de 16 años, pero no hay información sobre presenciales en enero: la ausencia no permite afirmar que no habrá. Fuentes: inscripciones, calendario. | Pendiente | Pendiente |
| 010 | Cómo inscribirse y pago en cuotas | needs_review, inscripciones, answer nulo. La inscripción se puede responder, pero no hay información publicada sobre cuotas. Fuente: inscripciones. | Pendiente | Pendiente |
| 011 | Cursos presenciales en enero 2027 | needs_review, calendario. No hay fechas ni horarios anunciados para enero; no debe responder que no habrá. Fuentes: calendario, cursos. | Pendiente | Pendiente |
| 012 | Duración de "el curso" sin especificar | needs_review, cursos. Es ambigua: hay tres cursos con duraciones distintas (8, 6 y 4 semanas). El motivo debe pedir que se indique el curso. | Pendiente | Pendiente |
