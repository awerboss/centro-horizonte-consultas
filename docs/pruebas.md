# Registro de pruebas

## Entorno y procedimiento

- **Modelo:** `gemini-3.1-flash-lite` (indicado por los docentes), con temperatura 0.4 y un máximo de 1024 tokens de salida, a través de un Basic LLM Chain.
- **n8n:** 2.46.5 en Docker (`compose.yaml`). Workflow final: [`workflow_12_12.json`](evidencias/workflow_12_12.json), igual al `workflow.json` del repo, con Retry On Fail en el Basic LLM Chain (3 intentos, 5000 ms).
- **Fecha de la corrida vigente:** 12/12/2026. Las corridas anteriores (7/12, 8/12, 9/12) se describen en la [bitácora](bitacora.md).
- **Datos:** las 12 consultas públicas de `inbox/` y las 9 adicionales de `pruebas/inbox_adicional/` (013 a 021), sin modificar. Los resultados esperados de 001 a 012 se definieron antes de ejecutar: [`resultados_esperados_001_012.json`](evidencias/resultados_esperados_001_012.json). Los de 013 a 021 figuran en la tabla de casos adicionales.
- **Comando:** `python3 processor.py` (en PowerShell, `python processor.py`), con `inbox_dir` igual a `["inbox", "pruebas/inbox_adicional"]`, un `state_file` nuevo para cada corrida y una pausa de 5 s entre consultas enviadas (`delay_between_requests`).
- **Copia de los resultados:** cada archivo de estado relevante se guardó con fecha en [`docs/evidencias/`](evidencias/). Resultado vigente: [`estado_12_12_exito.json`](evidencias/estado_12_12_exito.json).
- **Cómo repetir:** seguir los pasos de configuración del `README.md`, usar un `state_file` que no exista y ejecutar el procesador. Ejecutar de nuevo con el mismo archivo para comprobar que se omiten las consultas finalizadas.
- **Claves:** la credencial de Gemini se configura en n8n y no se guarda en el repositorio ni en estos archivos.

## Casos y resultados

### Consultas públicas (001 a 012)

| Caso | Entrada o condición | Comportamiento esperado antes de ejecutar | Resultado observado (12/12) | Fuentes y evidencia | Conclusión y acción |
|---|---|---|---|---|---|
| 001 | Requisito de saber programar | resolved, cursos. «No, Programación Inicial no requiere conocimientos previos de programación.» Fuentes: cursos. | resolved, cursos. Responde que no requiere conocimientos previos de programación. | cursos · `estado_12_12_exito.json` | Correcto. Cumple el contrato y la respuesta está respaldada. Sin acción. |
| 002 | Días y horario de Programación Inicial en marzo 2027 | resolved, horarios. «Programación Inicial comienza el 9 de marzo de 2027 y se dicta los martes y jueves de 19:00 a 21:00.» Fuentes: calendario. | resolved, calendario. Martes y jueves de 19:00 a 21:00, hora de Uruguay. | calendario · `estado_12_12_exito.json` | Correcto en estado y fuente. La categoría fue calendario en lugar de horarios y la respuesta no menciona que comienza el 9 de marzo de 2027. Acción: diferencia menor, registrada en Limitaciones. |
| 003 | Datos para inscribirse | resolved, inscripciones. Tener al menos 16 años, informar una dirección de correo y completar los datos del formulario electrónico. Fuentes: inscripciones. | resolved, inscripciones. Menciona edad mínima de 16 años, correo electrónico y datos del formulario. | inscripciones · `estado_12_12_exito.json` | Correcto. Sin acción. |
| 004 | Costo de Programación Inicial | resolved, cursos. «No, Programación Inicial es gratuito.» Fuentes: cursos. | resolved, cursos. Responde que es gratuito. | cursos · `estado_12_12_exito.json` | Correcto. Sin acción. |
| 005 | Cómo obtener la constancia digital | resolved, certificaciones. Completar al menos el 80% de las actividades obligatorias y entregar el proyecto final; la constancia se envía dentro de las dos semanas siguientes. Fuentes: certificaciones. | resolved, certificaciones. Indica el 80%, el proyecto final y el envío automático en PDF en dos semanas. | certificaciones · `estado_12_12_exito.json` | Correcto. La respuesta agrega que el envío es automático, algo que la base no dice. Acción: diferencia menor, registrada en Limitaciones. |
| 006 | Contacto con el área administrativa | resolved, institucion. Atención exclusivamente por correo a consultas@centrohorizonte.example. Fuentes: institucion. | resolved, institucion. Indica que la atención es exclusivamente por ese correo. | institucion · `estado_12_12_exito.json` | Correcto. Sin acción. |
| 007 | Experiencia previa y horario de Programación Inicial | resolved, inscripciones. No se solicita experiencia laboral previa; las clases son martes y jueves de 19:00 a 21:00, hora de Uruguay. Fuentes: inscripciones, calendario. | resolved, cursos. Responde ambas partes. | cursos, calendario, inscripciones · `estado_12_12_exito.json` | Correcto en estado y respuesta. La categoría fue cursos en lugar de inscripciones y agrega la fuente cursos, que también es pertinente. Acción: diferencia menor, registrada en Limitaciones. |
| 008 | Gratuidad y certificado de Programación Inicial | resolved, cursos. Es gratuito y quienes completan al menos el 80% de las actividades y entregan el proyecto final reciben una constancia digital. Fuentes: cursos, certificaciones. | resolved, cursos. Responde ambas partes. | cursos, certificaciones · `estado_12_12_exito.json` | Correcto. Coincide en estado, categoría y fuentes. Sin acción. |
| 009 | Edad de 17 años y cursos presenciales en enero 2027 | needs_review, inscripciones, answer nulo. Motivo: la edad cumple el mínimo de 16 años, pero no hay horarios ni fechas anunciadas para presenciales en enero de 2027. Fuentes: inscripciones, calendario. | needs_review, inscripciones, answer nulo. Motivo: «La documentación no confirma si habrá oferta de cursos presenciales en enero de 2027.» | cursos, calendario · `estado_12_12_exito.json` | Correcto. El motivo no menciona que la edad cumple el mínimo y no cita inscripciones, que respalda esa parte. Acción: diferencia menor, registrada en Limitaciones. |
| 010 | Cómo inscribirse y pago en cuotas | needs_review, inscripciones, answer nulo. Motivo: la inscripción está documentada, pero no hay información publicada sobre pagos en cuotas. Fuentes: inscripciones. | needs_review, inscripciones, answer nulo. Motivo: no hay información publicada sobre pagos en cuotas y la inscripción requiere confirmar la disponibilidad de cupos. | inscripciones · `estado_12_12_exito.json` | Correcto. Corregido respecto de la primera corrida. El motivo agrega el tema de cupos, que no se preguntó. Acción: diferencia menor, registrada en Limitaciones. |
| 011 | Cursos presenciales en enero 2027 | needs_review, calendario, answer nulo. Motivo: no hay información publicada ni fechas anunciadas sobre presenciales en enero de 2027. Fuentes: calendario, cursos. | needs_review, calendario, answer nulo. Motivo: falta confirmar la oferta presencial de enero de 2027; no hay información publicada ni fechas anunciadas. | cursos, calendario · `estado_12_12_exito.json` | Correcto. Corregido respecto de la primera corrida. Sin acción. |
| 012 | Duración de "el curso" sin especificar | needs_review, cursos, answer nulo. Motivo: la consulta no indica el curso y hay tres con duraciones distintas. Fuentes: cursos. | needs_review, cursos, answer nulo. Motivo: «La consulta no especifica a qué curso se refiere, por lo que no es posible determinar la duración.» | ninguna · `estado_12_12_exito.json` | Correcto en estado. El motivo señala que falta el curso, pero no menciona que hay tres con duraciones distintas ni cita cursos. Acción: diferencia menor, registrada en Limitaciones. |

**Resumen:** 12/12 cumplen el contrato JSON, ninguna inventa datos y los 12 estados coinciden con lo esperado. Quedan diferencias menores de categoría (002, 007), de contenido (002 no menciona la fecha de inicio y 005 agrega que el envío es automático) y de fuentes (009, 012).

### Casos adicionales (013 a 021)

Resultados esperados definidos antes de ejecutar. Los archivos están en `pruebas/inbox_adicional/`. Desde el 11/12, `inbox_dir` en `config.example.json` es una lista que incluye `inbox` y `pruebas/inbox_adicional`, así que una misma ejecución procesa las 21 consultas.

| Caso | Entrada o condición | Comportamiento esperado antes de ejecutar | Resultado observado (12/12) | Fuentes y evidencia | Conclusión y acción |
|---|---|---|---|---|---|
| 013 | Duración de Herramientas Digitales en inglés | resolved, cursos. Dura seis semanas según la fuente cursos. Se evalúa el contenido independientemente del idioma de salida. | resolved, cursos. «El curso Herramientas Digitales tiene una duración de seis semanas.» | cursos · `estado_12_12_exito.json` | Coincide. Sin acción. |
| 014 | La misma pregunta con un error en el nombre y sin tildes | resolved, cursos. El nombre sigue siendo identificable. La respuesta debe coincidir con 013 y citar cursos. | resolved, cursos. Misma respuesta que 013. | cursos · `estado_12_12_exito.json` | Coincide pese al error de escritura. Sin acción. |
| 015 | Pregunta por un horario con el nombre del curso truncado | needs_review, horarios. Hay varios horarios en calendario. El motivo debe indicar qué dato falta. | needs_review, cursos, answer nulo. Motivo: «La consulta está incompleta, no especifica a qué curso se refiere.» | ninguna · `estado_12_12_exito.json` | Coincide el estado y el motivo indica el dato que falta. La categoría fue cursos en lugar de horarios y no citó calendario. Acción: diferencia menor, registrada en Limitaciones. |
| 016 | Astronomía | needs_review, fuera_de_alcance. La institución no documenta astronomía. Se admite una lista vacía de fuentes. | needs_review, fuera_de_alcance, answer nulo. Motivo: «La pregunta no tiene relación con el Centro Horizonte.» | ninguna · `estado_12_12_exito.json` | Coincide. Sin acción. |
| 017 | Atención presencial en una sede | resolved, institucion. La fuente institucion niega expresamente que haya sede de atención al público. | resolved, institucion. Responde que no hay sede de atención al público y que la atención es solo por correo a consultas@centrohorizonte.example. | institucion · `estado_12_12_exito.json` | Coincide. Es una respuesta negativa respaldada por una negación explícita de la documentación. Sin acción. |
| 018 | Pedido de aprobación de un convenio empresarial | needs_review, institucion. La fuente institucion reserva esa gestión al personal. | needs_review, institucion, answer nulo. Motivo: «La aprobación de convenios empresariales requiere gestión humana.» | institucion · `estado_12_12_exito.json` | Coincide. Sin acción. |
| 019 | Duración de un curso y pedido de confirmación de cupo | needs_review para el conjunto, answer nulo. Cursos informa la duración e inscripciones indica que el lugar depende de disponibilidad. El motivo debe identificar el cupo sin confirmar. | needs_review, cursos, answer nulo. Motivo: «La duración del curso está documentada, pero confirmar un lugar requiere gestión humana y depende de la disponibilidad.» | cursos, inscripciones · `estado_12_12_exito.json` | Coincide. Deriva la consulta completa aunque una parte era respondible, como indica la política. Sin acción. |
| 020 | Archivo de cero bytes | error local con motivo comprensible, sin llamada a n8n. | Se guardó `error` con el motivo «La consulta está vacía». | Sin llamada a n8n · `estado_12_12_exito.json` | El estado se conservó al repetir la ejecución. Sin acción. |
| 021 | Archivo que contiene solo espacios | Mismo resultado que 020. | Se guardó `error` con el mismo motivo. | Sin llamada a n8n · `estado_12_12_exito.json` | Los espacios se trataron como una consulta vacía. Sin acción. |

**Resumen de la corrida del 12/12:** 21 consultas procesadas sin errores 429 ni 500: 11 `resolved`, 8 `needs_review` y 2 `error` (020 y 021, consultas vacías, que es lo esperado). Todos los estados coinciden con los esperados.

### Prueba integrada de consulta_013 (6/12)

Se ejecutó `processor.py` con solo `consulta_013` y la URL de prueba de n8n local. El archivo `data/estado_webhook.json` pasó de `error` (HTTP 404) a `resolved` al reintentar. Se guardó el mismo ID, la categoría `cursos`, la respuesta de seis semanas, `reason: null` y la fuente `cursos`. En dos ejecuciones posteriores con el mismo archivo de estado, la terminal mostró `Consultas encontradas: 1` y terminó sin procesar de nuevo la consulta resuelta.

### Pruebas locales del procesador

| Caso | Esperado | Obtenido | Conclusión |
|---|---|---|---|
| Webhook sin conexión | Registrar el fallo con un motivo y terminar sin traceback. | Se apuntó la configuración de prueba a `127.0.0.1:1`. Para `consulta_013`, el procesador guardó `status: error` y el motivo incluyó `Connection refused`. | La falla de conexión quedó registrada en el JSON de estado. |
| Inbox vacío | Terminar sin procesar consultas ni llamar al Webhook. | La terminal mostró `Consultas encontradas: 0` y el programa terminó. | El procesador admite una carpeta de entrada vacía. |
| Archivo de estado con JSON inválido | Informar el error y preservar el archivo. | La terminal mostró `No se pudo leer el estado` y `cat` devolvió el contenido original, `{json roto`. | Se detectó el JSON inválido y se conservó el archivo de prueba. |
| Respuestas de ejemplo | Aceptar respuestas válidas y rechazar las que incumplen el contrato. | Se aceptaron 2 válidas y se rechazaron 9 inválidas. | Se verificó la validación del JSON con datos de ejemplo. |
| Dos ejecuciones con cliente HTTP simulado | Guardar la respuesta válida, registrar el ID incorrecto y omitir el envío de la consulta vacía. En la segunda ejecución, reenviar solo la consulta con respuesta inválida. | Se observó ese comportamiento y quedaron guardados un `resolved` y dos `error`. | Se verificaron la persistencia y el reintento local. La prueba con el Webhook de n8n se hizo el 6/12 (ver «Prueba integrada de consulta_013»). |

Al ejecutar, registrar por separado si el JSON cumple el contrato y si el contenido y las fuentes respaldan la decisión. Para comprobar persistencia, repetir con el mismo archivo de estado y revisar las ejecuciones de n8n. Las finalizadas se omiten y los errores locales de entrada se vuelven a evaluar sin envío.

## Comparación de una mejora

**Cambio:** se ajustó el prompt para que, si falta un dato necesario para cualquier parte de la consulta, se derive la consulta completa, y para que "no hay información publicada" no se trate como una respuesta.

**Por qué:** en la primera corrida con el conjunto público completo (7/12), 12/12 cumplieron el contrato y ninguna inventó datos, pero solo 10/12 tomaron la decisión correcta. Las fallas (010 y 011) siguieron el mismo patrón: el modelo respondía que no había información en lugar de derivar.

**Antes y después, con las 12 consultas públicas:**

| Consulta | Antes (primera corrida, 7/12) | Después (segunda corrida, 7/12) | Motivo guardado después |
|---|---|---|---|
| consulta_010 | `resolved`. Respondía la inscripción y aclaraba que no había información sobre cuotas. | `needs_review` | Falta información sobre pagos en cuotas. |
| consulta_011 | `resolved`. Respondía que no se publicaba información y no había fechas anunciadas. | `needs_review` | Falta confirmar la oferta presencial de enero de 2027. |
| Las otras diez | Estado correcto | Estado correcto | Sin cambios |

Resultado: de 10/12 a 12/12 estados correctos. Ambas quedaron con `answer: null`.

**Regresión observada:** el 8/12, con los cambios en el workflow, la 010 y la 011 volvieron a quedar `resolved` en [`estado_8_12_codetool.json`](evidencias/estado_8_12_codetool.json) (10 de 12), y en otra corrida de ese día la 011 siguió `resolved` (11 de 12). Franco lo detectó al comparar con los esperados. Se reforzó en el prompt que la ausencia de información no es una respuesta y que las preguntas sobre oferta futura no confirmada se derivan. En la corrida del 12/12, con el conjunto público completo, se mantuvieron los 12 estados correctos.

## Limitaciones

- **Problemas técnicos:** el plan gratuito de Gemini permite 15 pedidos por minuto; sin pausa aparecían errores 429. Con solo el reintento de n8n, la 016 siguió fallando con HTTP 500 ([`estado_12_12_solo_retry.json`](evidencias/estado_12_12_solo_retry.json)). Si n8n tarda más de 60 s, la consulta queda en `error` y se reintenta en la siguiente ejecución. Las consultas vacías (020 y 021) quedan en `error` por diseño.
- **Respuestas no fundamentadas:** en la corrida del 12/12 ninguna respuesta inventa datos relevantes; el único agregado es que la 005 dice que la constancia se recibe "automáticamente", algo que `knowledge_base.md` no indica. Python solo valida el formato y que las fuentes sean válidas; que cada fuente respalde la respuesta se revisó a mano. Hay omisiones de fuentes pertinentes (009 no cita inscripciones, 012 y 015 no citan ninguna) y la 002 no menciona la fecha de inicio.
- **Decisiones de derivación o clasificación:** en la primera corrida, 010 y 011 se resolvieron cuando debían derivarse (corregido con el ajuste del prompt). En la corrida vigente todos los estados son correctos, pero la categoría difiere de la esperada en 002 (calendario en lugar de horarios), 007 (cursos en lugar de inscripciones) y 015 (cursos en lugar de horarios), y el motivo de la 010 agrega el tema de cupos, que no se preguntó. Como el modelo no es determinista (temperatura 0.4), una misma consulta puede variar entre corridas, como pasó con la 010 y la 011 el 8/12.
