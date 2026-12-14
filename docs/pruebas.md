# Pruebas del equipo

## Consultas originales

Esperado: resultados definidos por Franco antes de ejecutar, contrastados con `knowledge_base.md` ([`resultados_esperados_001_012.json`](evidencias/resultados_esperados_001_012.json)). Obtenido: corrida del 12/12 ([`estado_12_12_exito.json`](evidencias/estado_12_12_exito.json)), con el prompt ajustado, el Basic LLM Chain y la pausa entre consultas.

| Consulta | Condición | Esperado y fundamento | Obtenido (12/12) | Conclusión |
|---|---|---|---|---|
| 001 | Requisito de saber programar | resolved, cursos. «No, Programación Inicial no requiere conocimientos previos de programación.» Fuentes: cursos. | resolved, cursos. Responde que no requiere conocimientos previos de programación. Fuentes: cursos. | Correcto. Cumple el contrato y la respuesta está respaldada. |
| 002 | Días y horario de Programación Inicial en marzo 2027 | resolved, horarios. «Programación Inicial comienza el 9 de marzo de 2027 y se dicta los martes y jueves de 19:00 a 21:00.» Fuentes: calendario. | resolved, calendario. Martes y jueves de 19:00 a 21:00, hora de Uruguay. Fuentes: calendario. | Correcto en estado y fuente. La categoría fue calendario en lugar de horarios y la respuesta no menciona que comienza el 9 de marzo de 2027. |
| 003 | Datos para inscribirse | resolved, inscripciones. Tener al menos 16 años, informar una dirección de correo y completar los datos del formulario electrónico. Fuentes: inscripciones. | resolved, inscripciones. Menciona edad mínima de 16 años, correo electrónico y datos del formulario. Fuentes: inscripciones. | Correcto. |
| 004 | Costo de Programación Inicial | resolved, cursos. «No, Programación Inicial es gratuito.» Fuentes: cursos. | resolved, cursos. Responde que es gratuito. Fuentes: cursos. | Correcto. |
| 005 | Cómo obtener la constancia digital | resolved, certificaciones. Completar al menos el 80% de las actividades obligatorias y entregar el proyecto final; la constancia se envía dentro de las dos semanas siguientes. Fuentes: certificaciones. | resolved, certificaciones. Indica el 80%, el proyecto final y el envío automático en PDF en dos semanas. Fuentes: certificaciones. | Correcto. |
| 006 | Contacto con el área administrativa | resolved, institucion. Atención exclusivamente por correo a consultas@centrohorizonte.example. Fuentes: institucion. | resolved, institucion. Indica que la atención es exclusivamente por ese correo. Fuentes: institucion. | Correcto. |
| 007 | Experiencia previa y horario de Programación Inicial | resolved, inscripciones. No se solicita experiencia laboral previa; las clases son martes y jueves de 19:00 a 21:00, hora de Uruguay. Fuentes: inscripciones, calendario. | resolved, cursos. Responde ambas partes. Fuentes: cursos, calendario, inscripciones. | Correcto en estado y respuesta. La categoría fue cursos en lugar de inscripciones y agrega la fuente cursos, que también es pertinente. |
| 008 | Gratuidad y certificado de Programación Inicial | resolved, cursos. Es gratuito y quienes completan al menos el 80% de las actividades y entregan el proyecto final reciben una constancia digital. Fuentes: cursos, certificaciones. | resolved, cursos. Responde ambas partes. Fuentes: cursos, certificaciones. | Correcto. Coincide en estado, categoría y fuentes. |
| 009 | Edad de 17 años y cursos presenciales en enero 2027 | needs_review, inscripciones, answer nulo. Motivo: la edad cumple el mínimo de 16 años, pero no hay horarios ni fechas anunciadas para presenciales en enero de 2027. Fuentes: inscripciones, calendario. | needs_review, inscripciones, answer nulo. Motivo: «La documentación no confirma si habrá oferta de cursos presenciales en enero de 2027.» Fuentes: cursos, calendario. | Correcto. El motivo no menciona que la edad cumple el mínimo y no cita inscripciones, que respalda esa parte. |
| 010 | Cómo inscribirse y pago en cuotas | needs_review, inscripciones, answer nulo. Motivo: la inscripción está documentada, pero no hay información publicada sobre pagos en cuotas. Fuentes: inscripciones. | needs_review, inscripciones, answer nulo. Motivo: no hay información publicada sobre pagos en cuotas y la inscripción requiere confirmar la disponibilidad de cupos. Fuentes: inscripciones. | Correcto. Corregido respecto de la primera corrida. El motivo agrega el tema de cupos, que no se preguntó. |
| 011 | Cursos presenciales en enero 2027 | needs_review, calendario, answer nulo. Motivo: no hay información publicada ni fechas anunciadas sobre presenciales en enero de 2027. Fuentes: calendario, cursos. | needs_review, calendario, answer nulo. Motivo: falta confirmar la oferta presencial de enero de 2027; no hay información publicada ni fechas anunciadas. Fuentes: cursos, calendario. | Correcto. Corregido respecto de la primera corrida. |
| 012 | Duración de "el curso" sin especificar | needs_review, cursos, answer nulo. Motivo: la consulta no indica el curso y hay tres con duraciones distintas. Fuentes: cursos. | needs_review, cursos, answer nulo. Motivo: «La consulta no especifica a qué curso se refiere, por lo que no es posible determinar la duración.» Fuentes: ninguna. | Correcto en estado. El motivo señala que falta el curso, pero no menciona que hay tres con duraciones distintas ni cita cursos. |

**Resumen (12/12):** 12/12 cumplen el contrato JSON, ninguna inventa datos y los 12 estados coinciden con lo esperado. Quedan diferencias menores de categoría (002, 007), de contenido (002 no menciona la fecha de inicio) y de fuentes (009, 012).

### Antecedente: primera corrida y ajuste del prompt (7/12)

En la primera corrida, 12/12 cumplieron el contrato y ninguna inventó datos, pero solo 10/12 tomaron la decisión correcta. Las fallas (010 y 011) siguieron el mismo patrón: el modelo trataba "no hay información publicada" como una respuesta válida en lugar de derivar. Se ajustó el prompt para derivar la consulta completa si falta un dato necesario para cualquier parte, y se volvieron a ejecutar las 12 con un archivo de estado nuevo. Los 12 estados coincidieron con lo esperado.

| Consulta | Primera corrida | Segunda corrida | Motivo guardado en la segunda corrida |
|---|---|---|---|
| consulta_010 | `resolved`. Respondía la inscripción y aclaraba que no había información sobre cuotas. | `needs_review` | Falta información sobre pagos en cuotas. |
| consulta_011 | `resolved`. Respondía que no se publicaba información y no había fechas anunciadas. | `needs_review` | Falta confirmar la oferta presencial de enero de 2027. |

Ambas quedaron con `answer: null`. Los estados de las otras diez consultas coincidieron con los de la primera corrida.

## Casos adicionales

### Prueba integrada de consulta_013

En dos ejecuciones posteriores con la misma configuración y el mismo archivo de estado, la terminal mostró `Consultas encontradas: 1` y terminó sin procesar de nuevo la consulta resuelta.

Se ejecutó `processor.py` con solo `consulta_013` y la URL de prueba de n8n local. El archivo `data/estado_webhook.json` pasó de `error` (HTTP 404) a `resolved` al reintentar. Se guardó el mismo ID, la categoría `cursos`, la respuesta de seis semanas, `reason: null` y la fuente `cursos`. El resultado coincide con la base institucional y confirma el recorrido completo con una consulta en inglés.

Resultados esperados definidos antes de ejecutar. Los archivos están en `pruebas/inbox_adicional/`. Desde el 11/12, `inbox_dir` en `config.example.json` es una lista que incluye `inbox` y `pruebas/inbox_adicional`, así que una misma ejecución procesa las 21 consultas. Los resultados de la tabla provienen de la corrida del 12/12 ([`estado_12_12_exito.json`](evidencias/estado_12_12_exito.json)).

| Consulta | Condición | Esperado y fundamento | Obtenido | Conclusión |
|---|---|---|---|---|
| 013 | Duración de Herramientas Digitales en inglés | resolved, cursos. Dura seis semanas según la fuente cursos. Se evalúa el contenido independientemente del idioma de salida. | resolved, cursos. «El curso Herramientas Digitales tiene una duración de seis semanas.» Fuentes: cursos. | Coincide. |
| 014 | La misma pregunta con un error en el nombre y sin tildes | resolved, cursos. El nombre sigue siendo identificable. La respuesta debe coincidir con 013 y citar cursos. | resolved, cursos. Misma respuesta que 013. Fuentes: cursos. | Coincide pese al error de escritura. |
| 015 | Pregunta por un horario con el nombre del curso truncado | needs_review, horarios. Hay varios horarios en calendario. El motivo debe indicar qué dato falta. | needs_review, cursos, answer nulo, sources vacío. Motivo: «La consulta está incompleta, no especifica a qué curso se refiere.» | Coincide el estado y el motivo indica el dato que falta. La categoría fue cursos en lugar de horarios y no citó calendario. |
| 016 | Astronomía | needs_review, fuera_de_alcance. La institución no documenta astronomía. Se admite una lista vacía de fuentes. | needs_review, fuera_de_alcance, answer nulo y sources vacío. Motivo: «La pregunta no tiene relación con el Centro Horizonte.» | Coincide. |
| 017 | Atención presencial en una sede | resolved, institucion. La fuente institucion niega expresamente que haya sede de atención al público. | resolved, institucion. Responde que no hay sede de atención al público y que la atención es solo por correo a consultas@centrohorizonte.example. Fuentes: institucion. | Coincide. Es una respuesta negativa respaldada por una negación explícita de la documentación. |
| 018 | Pedido de aprobación de un convenio empresarial | needs_review, institucion. La fuente institucion reserva esa gestión al personal. | needs_review, institucion, answer nulo. Motivo: «La aprobación de convenios empresariales requiere gestión humana.» Fuentes: institucion. | Coincide. |
| 019 | Duración de un curso y pedido de confirmación de cupo | needs_review para el conjunto, answer nulo. Cursos informa la duración e inscripciones indica que el lugar depende de disponibilidad. El motivo debe identificar el cupo sin confirmar. | needs_review, cursos, answer nulo. Motivo: «La duración del curso está documentada, pero confirmar un lugar requiere gestión humana y depende de la disponibilidad.» Fuentes: cursos, inscripciones. | Coincide. Deriva la consulta completa aunque una parte era respondible, como indica la política. |
| 020 | Archivo de cero bytes | error local con motivo comprensible, sin llamada a n8n. | Se guardó `error` con el motivo «La consulta está vacía». | El estado se conservó al repetir la ejecución. |
| 021 | Archivo que contiene solo espacios | Mismo resultado que 020. | Se guardó `error` con el mismo motivo. | Los espacios se trataron como una consulta vacía. |

### Corrida completa del 12/12 (con pausa entre consultas)

Se procesaron las 21 consultas (`inbox` y `pruebas/inbox_adicional`) con Retry On Fail en n8n y `delay_between_requests: 5` en Python. No hubo errores 429 ni 500. Resultado: 11 `resolved`, 8 `needs_review` y 2 `error` (020 y 021, consultas vacías, que es lo esperado). Todos los estados coinciden con los esperados. Evidencia: [`estado_12_12_exito.json`](evidencias/estado_12_12_exito.json).

## Pruebas locales del procesador

| Caso | Esperado | Obtenido | Conclusión |
|---|---|---|---|
| Webhook sin conexión | Registrar el fallo con un motivo y terminar sin traceback. | Se apuntó la configuración de prueba a `127.0.0.1:1`. Para `consulta_013`, el procesador guardó `status: error` y el motivo incluyó `Connection refused`. | La falla de conexión quedó registrada en el JSON de estado. |
| Inbox vacío | Terminar sin procesar consultas ni llamar al Webhook. | La terminal mostró `Consultas encontradas: 0` y el programa terminó. | El procesador admite una carpeta de entrada vacía. |
| Archivo de estado con JSON inválido | Informar el error y preservar el archivo. | La terminal mostró `No se pudo leer el estado` y `cat` devolvió el contenido original, `{json roto`. | Se detectó el JSON inválido y se conservó el archivo de prueba. |
| Respuestas de ejemplo | Aceptar respuestas válidas y rechazar las que incumplen el contrato. | Se aceptaron 2 válidas y se rechazaron 9 inválidas. | Se verificó la validación del JSON con datos de ejemplo. |
| Dos ejecuciones con cliente HTTP simulado | Guardar la respuesta válida, registrar el ID incorrecto y omitir el envío de la consulta vacía. En la segunda ejecución, reenviar solo la consulta con respuesta inválida. | Se observó ese comportamiento y quedaron guardados un `resolved` y dos `error`. | Se verificaron la persistencia y el reintento local. La prueba con el Webhook de n8n se hizo el 6/12 (ver «Prueba integrada de consulta_013»). |

Al ejecutar, registrar por separado si el JSON cumple el contrato y si el contenido y las fuentes respaldan la decisión. Para comprobar persistencia, repetir con el mismo archivo de estado y revisar las ejecuciones de n8n. Las finalizadas se omiten y los errores locales de entrada se vuelven a evaluar sin envío.
