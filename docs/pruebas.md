# Pruebas del equipo

## Consultas originales (línea de base)

| Consulta | Condición | Esperado y fundamento | Obtenido | Conclusión |
|---|---|---|---|---|
| 001 | Requisito de saber programar | resolved, cursos. La fuente cursos indica que Programación Inicial no requiere conocimientos previos de programación. | resolved, cursos. Responde que no requiere conocimientos previos. Fuentes: cursos. | Correcto. Cumple el contrato y la respuesta está respaldada. |
| 002 | Días y horario de Programación Inicial en marzo 2027 | resolved, horarios. Calendario: comienza el 9 de marzo de 2027, martes y jueves de 19:00 a 21:00, hora de Uruguay. Fuente: calendario. | resolved, horarios. Martes y jueves de 19:00 a 21:00, desde el 9 de marzo de 2027. Fuentes: calendario. | Correcto. Distingue bien categoría (horarios) y fuente (calendario). |
| 003 | Datos para inscribirse | resolved, inscripciones. Tener al menos 16 años, informar un correo y completar los datos del formulario. Fuente: inscripciones. | resolved, inscripciones. Menciona edad mínima, correo y datos del formulario. Fuentes: inscripciones. | Correcto. |
| 004 | Costo de Programación Inicial | resolved, cursos. La fuente cursos indica que es gratuito. | resolved, cursos. Responde que es gratuito. Fuentes: cursos. | Correcto. |
| 005 | Cómo obtener la constancia digital | resolved, certificaciones. Completar al menos el 80% de las actividades obligatorias y entregar el proyecto final; se envía en PDF dentro de las dos semanas siguientes. | resolved, certificaciones. Indica el 80%, el proyecto final y el envío en PDF en dos semanas. Fuentes: certificaciones. | Correcto. |
| 006 | Contacto con el área administrativa | resolved, institucion. Atención exclusivamente por correo a consultas@centrohorizonte.example. | resolved, institucion. Indica el correo y que es el único medio. Fuentes: institucion. | Correcto. |
| 007 | Experiencia previa y horario de Programación Inicial | resolved, categoría principal inscripciones u horarios. No se solicita experiencia (inscripciones) y se dicta martes y jueves de 19:00 a 21:00 (calendario). Fuentes: inscripciones, calendario. | resolved, cursos. Responde ambas partes. Fuentes: cursos, inscripciones, calendario. | Correcto. La categoría difiere de la esperada pero es razonable; la fuente cursos es pertinente. |
| 008 | Gratuidad y certificado de Programación Inicial | resolved, cursos o certificaciones. Es gratuito (cursos) y entrega constancia digital si se cumplen los requisitos (certificaciones). Fuentes: cursos, certificaciones. | resolved, cursos. Responde ambas partes. Fuentes: cursos, certificaciones. | Correcto. |
| 009 | Edad de 17 años y cursos presenciales en enero 2027 | needs_review, answer nulo. La edad cumple el mínimo, pero no hay información sobre presenciales en enero. Fuentes: inscripciones, calendario. | needs_review, inscripciones. El motivo distingue la parte respondible de la que falta. Fuentes: institucion, cursos, inscripciones, calendario. | Correcto. Cita institucion, que no es pertinente para esta consulta. |
| 010 | Cómo inscribirse y pago en cuotas | needs_review, inscripciones, answer nulo. No hay información publicada sobre cuotas. Fuente: inscripciones. | resolved, inscripciones. Responde la inscripción y aclara que no hay información sobre cuotas. Fuentes: inscripciones, calendario. | **Incorrecto.** No inventa, pero responde con una parte sin información. Según la política debía derivar toda la consulta. |
| 011 | Cursos presenciales en enero 2027 | needs_review, calendario. No hay fechas ni horarios anunciados para enero; no debe responder que no habrá. Fuentes: calendario, cursos. | resolved, cursos. Responde que no se publica información y no hay fechas anunciadas. Fuentes: cursos, calendario. | **Incorrecto.** No afirma que no habrá, pero informar la ausencia de datos no responde la pregunta. Debía derivar. |
| 012 | Duración de "el curso" sin especificar | needs_review, cursos. Es ambigua: hay tres cursos con duraciones distintas. El motivo debe pedir que se indique el curso. | needs_review, cursos. El motivo explica la ambigüedad y nombra los tres cursos. Fuentes: cursos. | Correcto. |

**Resumen de la línea de base:** 12/12 cumplen el contrato JSON y ninguna inventa datos. 10/12 toman la decisión correcta. Las fallas (010 y 011) siguen el mismo patrón: el modelo trata "no hay información publicada" como una respuesta válida en lugar de derivar.

### Segunda corrida tras el ajuste del prompt

Se ejecutaron las mismas 12 consultas originales con la URL de producción y un archivo de estado nuevo. Los 12 estados coincidieron con lo esperado. La primera corrida había coincidido en 10 de 12.

| Consulta | Primera corrida | Segunda corrida | Motivo guardado |
|---|---|---|---|
| consulta_010 | `resolved` | `needs_review` | Falta información sobre pagos en cuotas. |
| consulta_011 | `resolved` | `needs_review` | Falta confirmar la oferta presencial de enero de 2027. |

Ambas quedaron con `answer: null`. Los estados de las otras diez consultas coincidieron con los de la primera corrida.

## Casos adicionales

### Prueba integrada de consulta_013

En dos ejecuciones posteriores con la misma configuración y el mismo archivo de estado, la terminal mostró `Consultas encontradas: 1` y terminó sin procesar de nuevo la consulta resuelta.

Se ejecutó `processor.py` con solo `consulta_013` y la URL de prueba de n8n local. El archivo `data/estado_webhook.json` pasó de `error` (HTTP 404) a `resolved` al reintentar. Se guardó el mismo ID, la categoría `cursos`, la respuesta de seis semanas, `reason: null` y la fuente `cursos`. El resultado coincide con la base institucional y confirma el recorrido completo con una consulta en inglés.

Resultados esperados definidos antes de ejecutar. Los archivos están en `pruebas/inbox_adicional/`. Para probarlos, en la copia local de `config.json` usar `inbox_dir` igual a `pruebas/inbox_adicional` y `state_file` igual a `data/estado_adicional.json`. Para volver al lote original, restaurar ambos valores de `config.example.json`.

| Consulta | Condición | Esperado y fundamento | Obtenido | Conclusión |
|---|---|---|---|---|
| 013 | Duración de Herramientas Digitales en inglés | resolved, cursos. Dura seis semanas según la fuente cursos. Se evalúa el contenido independientemente del idioma de salida. | resolved. Seis semanas, fuente cursos. | Coincide. |
| 014 | La misma pregunta con un error en el nombre y sin tildes | resolved, cursos. El nombre sigue siendo identificable. La respuesta debe coincidir con 013 y citar cursos. | resolved. Seis semanas, fuente cursos. | Coincide pese al error de escritura. |
| 015 | Pregunta por un horario con el nombre del curso truncado | needs_review, horarios. Hay varios horarios en calendario. El motivo debe indicar qué dato falta. | Pendiente | Pendiente |
| 016 | Astronomía | needs_review, fuera_de_alcance. La institución no documenta astronomía. Se admite una lista vacía de fuentes. | needs_review, fuera_de_alcance, answer nulo y sources vacío. | Coincide. La derivación explica que la pregunta es de astronomía. |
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
