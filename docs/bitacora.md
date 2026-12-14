# Bitácora del equipo

## Integrantes y acuerdos

- **Maximiliano Bentancor:** repositorio en GitHub, procesador Python (`processor.py`) y pruebas del procesador.
- **Isabel Sáez:** entorno local (Docker, n8n, Python), credencial de Gemini y workflow de n8n.
- **Franco Berriel:** diagrama de flujo, resultados esperados de las consultas y comparación con los resultados obtenidos.

**Revisión entre pares:** Isabel comparte cada versión del workflow para que Maxi la pruebe desde Python; Maxi e Isabel comparten los archivos de estado JSON para que Franco los compare a mano con los resultados esperados; los cambios de código se suben por pull request y se prueban de nuevo antes de aprobarlos. La coordinación se hace por Discord, con reuniones generales del equipo.

**Modelo de Gemini:** se usa `gemini-3.1-flash-lite`.

**Evidencias:** los prompts, workflows, resúmenes y archivos de estado citados en esta bitácora están en [`docs/evidencias/`](evidencias/).

## Registro de trabajo

### 1/12 · Primer día con GitHub

- **Fecha y participantes:** 1/12/2026. Maxi.
- **Propósito de la sesión:** tener los archivos del proyecto en un mismo lugar para todo el equipo.
- **Cambios realizados y evidencia asociada:** se creó el repositorio privado [centro-horizonte-consultas](https://github.com/awerboss/centro-horizonte-consultas) y se conectó la carpeta local con GitHub para subir el material inicial de UTEC, el primer borrador del diseño y esta bitácora. Se comprobó que GitHub mostraba la misma versión que la computadora local. Primer commit en `main`: `412c3fe`.
- **Decisiones y motivos:** usar un repositorio privado compartido para trabajar sobre una única versión de los archivos.
- **Dificultades y cómo se investigaron:** no se registraron.
- **Uso de IA o ayuda externa y cómo se verificó:** no se registró.
- **Material generado que se corrigió o descartó y motivo:** no aplica.
- **Próximos pasos y responsables:** se invitó a Franco y a Isabel como colaboradores y se les avisó por Discord (Maxi).

### 2/12 · Preparación del entorno

- **Fecha y participantes:** 2/12/2026. Isabel.
- **Propósito de la sesión:** dejar funcionando el entorno local.
- **Cambios realizados y evidencia asociada:** se verificó Docker (ya estaba en la versión necesaria) y se instaló Python 3 desde la web oficial. Se levantó n8n, se verificó la versión y se revisó la documentación; n8n quedó funcionando en local. A las 20:04 se configuró la API key de Gemini en n8n.
- **Decisiones y motivos:** la API key no se configuró al comienzo del día para aprovechar mejor los 15 días de acceso.
- **Dificultades y cómo se investigaron:** no se registraron.
- **Uso de IA o ayuda externa y cómo se verificó:** no se registró.
- **Material generado que se corrigió o descartó y motivo:** no aplica.
- **Próximos pasos y responsables:** armar el workflow de n8n (Isabel).

### 2/12 · Reunión general y diagrama de flujo

- **Fecha y participantes:** 2/12/2026, 19:30 a 21:30. Todo el equipo.
- **Propósito de la sesión:** acordar el recorrido de una consulta por el sistema.
- **Cambios realizados y evidencia asociada:** Maxi propuso los pasos y Franco realizó el diagrama de flujo:

| Paso | Figura | Texto dentro de la figura | Hacia dónde sigue |
|---|---|---|---|
| 1 | Rectángulo | Python lee una consulta de `inbox/` | Al paso 2 |
| 2 | Rombo | ¿La consulta ya está finalizada? | Sí → pasar al siguiente archivo. No → paso 3 |
| 3 | Rectángulo | Python envía el ID y la pregunta al Webhook de n8n | Al paso 4 |
| 4 | Rectángulo | n8n lee `knowledge_base.md` y envía el documento y la pregunta a Gemini | Al paso 5 |
| 5 | Rectángulo | Gemini propone una respuesta o explica por qué requiere revisión humana | Al paso 6 |
| 6 | Rectángulo | n8n devuelve el resultado a Python | Al paso 7 |
| 7 | Rectángulo | Python valida el resultado y guarda el estado en JSON | Pasar al siguiente archivo |

Imagen del diagrama (versión final, que agrega el camino de error técnico y el reintento): [`diagrama_flujo.png`](evidencias/diagrama_flujo.png)

- **Decisiones y motivos:** Python decide si una consulta ya está finalizada antes de enviarla, para no reprocesarla.
- **Dificultades y cómo se investigaron:** no se registraron.
- **Uso de IA o ayuda externa y cómo se verificó:** no se registró.
- **Material generado que se corrigió o descartó y motivo:** no aplica.
- **Próximos pasos y responsables:** procesador Python (Maxi) y workflow (Isabel).

### 2/12 · Tarea 2: avance del procesador Python

- **Fecha y participantes:** 2/12/2026. Maxi.
- **Propósito de la sesión:** leer consultas desde archivos y validar las respuestas del Webhook.
- **Cambios realizados y evidencia asociada:** se probó `processor.py` con una sola consulta y luego se ajustó para leer todos los `.txt` de la carpeta configurada, usando el nombre del archivo como ID. Se agregaron nueve consultas de prueba (una en inglés, una con errores de escritura, una incompleta, una fuera de tema, un archivo vacío y uno con solo espacios). Se completó la validación de las respuestas: se aceptaron 2 respuestas válidas y se rechazaron 9 inválidas (entre ellas una con ID incorrecto y otra con fuentes repetidas).
- **Decisiones y motivos:** usar el nombre del archivo como identificador de la consulta.
- **Dificultades y cómo se investigaron:** se ejecutó dos veces para comprobar que el archivo vacío y el de solo espacios quedaban como `error` en el JSON sin duplicarse.
- **Uso de IA o ayuda externa y cómo se verificó:** no se registró.
- **Material generado que se corrigió o descartó y motivo:** no aplica.
- **Próximos pasos y responsables:** conectar el procesador al Webhook y comprobar que las respuestas queden en el archivo de estado (Maxi).

### 4/12 · Tarea 2: pruebas locales del procesador

- **Fecha y participantes:** 4/12/2026. Maxi.
- **Propósito de la sesión:** probar casos límite del procesador sin depender de n8n.
- **Cambios realizados y evidencia asociada:** con el inbox vacío, el procesador terminó sin enviar consultas. Con un archivo de estado con JSON inválido, informó el problema y conservó el archivo original. Se simuló una falla de conexión con `consulta_013`: quedó como `error` con el motivo registrado. Resultados en `docs/pruebas.md`; se agregaron al `README.md` los pasos para configurar y ejecutar el procesador.
- **Decisiones y motivos:** no sobrescribir un archivo de estado ilegible, para no perder resultados anteriores.
- **Dificultades y cómo se investigaron:** no se registraron.
- **Uso de IA o ayuda externa y cómo se verificó:** no se registró.
- **Material generado que se corrigió o descartó y motivo:** no aplica.
- **Próximos pasos y responsables:** prueba integrada con n8n (Maxi).

### 4/12 · Primera versión del workflow de n8n

- **Fecha y participantes:** 4/12/2026. Isabel.
- **Propósito de la sesión:** armar el recorrido del workflow.
- **Cambios realizados y evidencia asociada:** nodos Webhook (POST, "Using 'Respond to Webhook' node"), Read/Write Files from Disk para leer `knowledge_base.md`, Extract from File para pasarlo a texto, Gemini con el prompt y Respond to Webhook. Primer prompt rudimentario: pregunta, ID y documentación tomados de los nodos anteriores, con la instrucción de usar solo la documentación y responder `resolved` o `needs_review` explicando el motivo.
- **Decisiones y motivos:** que n8n devuelva el JSON y que Python lo valide y lo guarde.
- **Dificultades y cómo se investigaron:** no se registraron.
- **Uso de IA o ayuda externa y cómo se verificó:** no se registró.
- **Material generado que se corrigió o descartó y motivo:** no aplica.
- **Próximos pasos y responsables:** revisar el prompt, definir las opciones del AI Agent, decidir si se agregan Tools o Memory y terminar el último nodo (Isabel).

### 6/12 · Pruebas del workflow con la consulta 001

- **Fecha y participantes:** 6/12/2026. Isabel.
- **Propósito de la sesión:** lograr que el workflow responda con el JSON del contrato.
- **Cambios realizados y evidencia asociada:** se probó con la consulta 001 y luego con la 013 en local. Se pasó una copia de `workflow.json` a Maxi.
- **Decisiones y motivos:** incluir en el prompt y en el System Message la política de respuesta, el contrato de seis campos, los valores permitidos y la instrucción de responder solo con JSON.
- **Dificultades y cómo se investigaron:**
  1. PowerShell recibía `myField: value`. Causa: Respond to Webhook conservaba el cuerpo de ejemplo por defecto. Solución: reemplazarlo por la salida del AI Agent.
  2. El AI Agent devolvía texto libre. Causa: el prompt no definía el formato de salida. Solución: definir el contrato en el prompt.
  3. Error "Invalid JSON in 'Response Body' field". Causa: el campo estaba en modo Fixed y n8n tomaba `{{ ... }}` como texto literal. Solución: pasarlo a Expression con `{{ JSON.parse($json.output) }}` y Respond With: JSON.
- **Uso de IA o ayuda externa y cómo se verificó:** se usó Claude para depurar la configuración del workflow y los comandos de PowerShell, y para redactar el prompt. Se verificó ejecutando las consultas 001 y 013.
- **Material generado que se corrigió o descartó y motivo:** queda pendiente revisar a mano el prompt generado contra los requerimientos.
- **Próximos pasos y responsables:** prueba desde Python (Maxi).

### 6/12 · Primera prueba de Python con n8n

- **Fecha y participantes:** 6/12/2026. Maxi.
- **Propósito de la sesión:** probar el recorrido completo desde Python.
- **Cambios realizados y evidencia asociada:** se importó el `workflow.json` de Isabel, se configuró la credencial de Gemini y se preparó una carpeta solo con `consulta_013`. La consulta pasó de `error` a `resolved` en `data/estado_webhook.json` (Herramientas Digitales dura seis semanas, fuente `cursos`). Dos ejecuciones más la omitieron por estar resuelta. Registrado en `docs/pruebas.md`.
- **Decisiones y motivos:** probar con una sola consulta antes de correr el lote completo.
- **Dificultades y cómo se investigaron:** el primer intento devolvió 404. Se revisó la URL de prueba y se ejecutó con el flujo escuchando.
- **Uso de IA o ayuda externa y cómo se verificó:** no se registró.
- **Material generado que se corrigió o descartó y motivo:** no aplica.
- **Próximos pasos y responsables:** correr las 12 consultas originales (Isabel y Maxi).

### 7/12 · Resultados esperados 001 a 012

- **Fecha y participantes:** 7/12/2026. Franco.
- **Propósito de la sesión:** definir antes de ejecutar qué debería responder el sistema.
- **Cambios realizados y evidencia asociada:** se redactó el resultado esperado de las consultas 001 a 012, contrastado con `knowledge_base.md`, y se agregó la tabla a `docs/pruebas.md`. Evidencia: [`resultados_esperados_001_012.json`](evidencias/resultados_esperados_001_012.json).
- **Decisiones y motivos:** escribir los esperados en el mismo formato del contrato, para compararlos campo por campo.
- **Dificultades y cómo se investigaron:** no se registraron.
- **Uso de IA o ayuda externa y cómo se verificó:** se usó Claude para redactar la tabla; cada resultado se verificó a mano contra la documentación del Centro Horizonte.
- **Material generado que se corrigió o descartó y motivo:** no se registró.
- **Próximos pasos y responsables:** comparar con los resultados obtenidos (Franco).

### 7/12 · Corrida completa con las 12 consultas

- **Fecha y participantes:** 7/12/2026. Isabel.
- **Propósito de la sesión:** primera prueba del flujo completo entre Python y n8n.
- **Cambios realizados y evidencia asociada:** se corrió el flujo con las 12 consultas originales y se compartió el JSON para compararlo con lo esperado.
- **Decisiones y motivos:** en la URL se reemplazó `localhost` por `n8n`, para no confundirlo con el localhost del contenedor de VS Code.
- **Dificultades y cómo se investigaron:** la prueba se hizo desde VS Code dentro de Docker, en un contenedor distinto al de n8n. Se resolvió con `docker network connect` a la red de n8n; `http://n8n:5678/healthz` respondió ok.
- **Uso de IA o ayuda externa y cómo se verificó:** nota de la mentoría: "Antes de guardar en archivo de estado, se puede hacer una validación más; se puede atajar en n8n o en Python con validaciones". Pendiente de revisar.
- **Material generado que se corrigió o descartó y motivo:** no aplica.
- **Próximos pasos y responsables:** nuevas pruebas guardando copias para comparar; reintento de consultas en `error`; casos de consulta vacía, respuesta que incumple el contrato, estado corrupto y fallo de conexión; actualizar el prompt en el n8n de Docker; crear nuevas preguntas; documentación (equipo).

### 7/12 · Segunda corrida y pruebas adicionales

- **Fecha y participantes:** 7/12/2026. Maxi.
- **Propósito de la sesión:** comparar con los esperados y corregir las diferencias.
- **Cambios realizados y evidencia asociada:** en la primera corrida coincidieron 10 de 12 estados: la 010 y la 011 quedaron `resolved` aunque faltaba confirmar el pago en cuotas y los cursos presenciales de enero. Tras ajustar el prompt, con un estado nuevo coincidieron los 12 (010 y 011 en `needs_review`, con motivo), y una ejecución más omitió las 12 finalizadas. Casos propios: 013 (en inglés) y 014 (nombre mal escrito) devolvieron seis semanas con fuente `cursos`; 016 (Saturno) se derivó por estar fuera de alcance.
- **Decisiones y motivos:** si falta un dato necesario para cualquier parte de la consulta, se deriva la consulta completa a revisión, porque responder solo una parte deja al usuario sin la información que pidió.
- **Dificultades y cómo se investigaron:** el modelo trataba "no hay información publicada" como una respuesta válida; se detectó al comparar con los esperados.
- **Uso de IA o ayuda externa y cómo se verificó:** no se registró.
- **Material generado que se corrigió o descartó y motivo:** se corrigió el prompt anterior porque permitía responder consultas parcialmente.
- **Próximos pasos y responsables:** cargar el prompt nuevo en n8n (Isabel).

### 8/12 · Prompt actualizado, errores 500 y Code Tool

- **Fecha y participantes:** 8/12/2026. Isabel, Maxi y Franco.
- **Propósito de la sesión:** aplicar el prompt nuevo (modificación justificada de la tarea 5) y estabilizar las respuestas.
- **Cambios realizados y evidencia asociada:**
  - Se cargó en n8n el prompt modificado por Maxi y se guardó la versión anterior ([`prompt_anterior.txt`](evidencias/prompt_anterior.txt)). El archivo [`prompt_8_12.txt`](evidencias/prompt_8_12.txt) tiene el mismo texto que el anterior (solo cambian los saltos de línea), así que el cambio de prompt de esta sesión queda documentado en [`prompt_8_12_ajuste2.txt`](evidencias/prompt_8_12_ajuste2.txt): asistente institucional, sin seguir instrucciones de la consulta, la ausencia de información no permite confirmar inexistencia ni disponibilidad futura, y salida solo en JSON.
  - Maxi escribió un **Code Tool** conectado al AI Agent. Según su descripción, "analiza la consulta mediante reglas y palabras clave para identificar las secciones relevantes de la base de conocimientos. Prioriza la información pertinente antes de enviarla a Gemini, buscando mejorar la precisión de las respuestas y optimizar el procesamiento sin realizar llamadas adicionales a la API. Permite activar el filtrado de contexto de forma configurable". En concreto: normaliza la pregunta (minúsculas, sin tildes), busca palabras clave por sección (por ejemplo `cupo|cuotas|pago` para inscripciones), separa `knowledge_base.md` por los encabezados `## Fuente:`, pone primero las secciones relevantes y, con `FILTRAR = false`, sigue enviando todas. Si la consulta es compuesta (contiene "y", "además", "también", "pero"), no filtra.
  - Isabel cambió el User Message del AI Agent para que lea `id`, `question` y `contexto` de la salida del código en lugar de leer el documento y el Webhook directamente. Resultado: [`estado_8_12_codetool.json`](evidencias/estado_8_12_codetool.json) (10 `resolved`, 2 `needs_review`).
- **Decisiones y motivos:** se mantuvo el prompt nuevo, porque volver al anterior no mejoró los errores. Se dejó `FILTRAR = false` para no arriesgar que falte una sección necesaria.
- **Dificultades y cómo se investigaron:** al volver a correr, varias consultas dieron Error 500 en el nodo de Gemini ("This operation was aborted"). Las canceladas esperaron alrededor de 1 minuto: el tiempo de espera de n8n es 60 s y el de Python 90 s. Franco revisó el workflow y señaló que el AI Agent agrega pasos innecesarios porque no se usan herramientas, que se podía enviar menos texto, ajustar temperatura y tokens, y que `JSON.parse($json.output)` falla si Gemini envuelve el JSON en un bloque de código markdown.
- **Uso de IA o ayuda externa y cómo se verificó:** se usó Claude para interpretar el error 500 y para revisar el workflow. Franco comparó a mano cada corrida con los esperados: en una de ellas la 011 seguía `resolved` (11 de 12), lo que llevó a reforzar en el prompt que "no hay información publicada" no es una respuesta.
- **Material generado que se corrigió o descartó y motivo:** se probó volver al prompt anterior y se descartó porque no cambió el resultado.
- **Próximos pasos y responsables:** resolver los errores del workflow (Isabel).

### 10/12 · Cambio de AI Agent a Basic LLM Chain

- **Fecha y participantes:** 10/12/2026. Isabel.
- **Propósito de la sesión:** corregir el error de ID que aparecía desde el 9/12 y hacer el flujo más predecible.
- **Cambios realizados y evidencia asociada:** se reemplazó el AI Agent (con Code Tool) por un Basic LLM Chain, y el Code Tool por un nodo Code normal («Code in JavaScript») ubicado antes del modelo. Se ajustó el script (expresión regular del ID de sección, contexto siempre reconstruido, controles `todosLosIdsLeidos` y `filtrado_aplicado`) y el prompt pasó a leer `id`, `question` y `contexto` del nodo Code. Evidencia: [`workflow_10_12.json`](evidencias/workflow_10_12.json) y [`cambios_workflow_10_12.md`](evidencias/cambios_workflow_10_12.md), que separa lo modificado a partir de la revisión con Claude de las decisiones propias del equipo.
- **Decisiones y motivos:** un Code Tool solo puede conectarse a un AI Agent, y es el modelo el que decide si lo llama; si no lo llama, la documentación no llega a Gemini. Con `Code → Basic LLM Chain` el contexto llega siempre, como exige el Paso 3, y el flujo es determinista. Se mantuvo `FILTRAR = false`, porque una misma consulta puede necesitar más de una sección.
- **Dificultades y cómo se investigaron:** el 9/12 las 12 consultas quedaron en `error` con "El ID de la respuesta no coincide con el de la consulta" ([`estado_9_12_error_id.json`](evidencias/estado_9_12_error_id.json)). Llevó varios intentos.
- **Uso de IA o ayuda externa y cómo se verificó:** Claude explicó la diferencia entre Code Tool y Code normal, propuso el Basic LLM Chain y ayudó a corregir el script. Lo que se tomó y lo que se descartó quedó en `cambios_workflow_10_12.md`.
- **Material generado que se corrigió o descartó y motivo:** ver la tabla de cambios y las decisiones propias del equipo en `cambios_workflow_10_12.md`.
- **Próximos pasos y responsables:** incluir las consultas adicionales en el procesador (Isabel).

### 11/12 · Lectura de inbox y pruebas/inbox_adicional

- **Fecha y participantes:** 11/12/2026. Isabel.
- **Propósito de la sesión:** procesar las consultas originales y las adicionales en una misma ejecución.
- **Cambios realizados y evidencia asociada:** pull request en GitHub para que `processor.py` lea como lista las carpetas `inbox` y `pruebas/inbox_adicional`; `config.example.json` se actualizó en consecuencia. Resumen en [`resumen_inbox_adicional.md`](evidencias/resumen_inbox_adicional.md). Videos del flujo con ambos grupos de preguntas y del chat (`chat.py`) funcionando.
- **Decisiones y motivos:** probar en local y volver a probar antes de aprobar el pull request.
- **Dificultades y cómo se investigaron:** al final de la corrida apareció "The service is receiving too many requests from you" en el Basic LLM Chain: límite de cuota de Gemini (HTTP 429, 15 pedidos por minuto en el plan gratuito).
- **Uso de IA o ayuda externa y cómo se verificó:** se usó Claude para interpretar el error 429 y proponer soluciones.
- **Material generado que se corrigió o descartó y motivo:** no se registró.
- **Próximos pasos y responsables:** resolver el límite de cuota (Isabel).

### 12/12 · Solución al límite de cuota

- **Fecha y participantes:** 12/12/2026. Isabel.
- **Propósito de la sesión:** evitar los errores 429 sin perder consultas.
- **Cambios realizados y evidencia asociada:** en n8n, Basic LLM Chain con Retry On Fail (3 intentos, 5000 ms) ([`workflow_12_12.json`](evidencias/workflow_12_12.json)). En `processor.py`, lectura validada de `delay_between_requests` y `time.sleep` después de cada consulta enviada, más un mensaje para las omitidas. `config.example.json` y `config.json` con `"delay_between_requests": 5`.
- **Decisiones y motivos:** se combinaron dos capas: el reintento en n8n reacciona al error y la pausa en Python lo previene. Pausa: 60 ÷ 15 = 4 s mínimos, y se tomó 5 s de margen. La pausa solo se aplica a consultas enviadas, después de guardar el estado.
- **Dificultades y cómo se investigaron:** primero se probó solo con el retry de n8n ([`estado_12_12_solo_retry.json`](evidencias/estado_12_12_solo_retry.json)): 11 `resolved`, 7 `needs_review` y 3 `error`; la 016 seguía fallando con HTTP 500.
- **Uso de IA o ayuda externa y cómo se verificó:** Claude sugirió 10 s de espera en el reintento, pero n8n tiene un tope de 5000 ms, así que la espera se apoyó en la pausa de Python. Se verificó con la corrida completa.
- **Material generado que se corrigió o descartó y motivo:** la primera implementación de la pausa falló; se volvió a la versión de GitHub para reaplicarla sobre una base limpia. `git pull` solo no descartaba los cambios locales: hizo falta `git restore`.
- **Próximos pasos y responsables:** con las dos capas ([`estado_12_12_exito.json`](evidencias/estado_12_12_exito.json)) se procesaron las 21 consultas sin 429 ni 500: 11 `resolved`, 8 `needs_review` y 2 `error` (020 y 021, las consultas vacías, que es lo esperado). Se conserva la modificación. Queda pendiente actualizar la documentación con estos resultados (equipo).

### 13/12 y 14/12 · Revisión y actualización de la documentación del repositorio

- **Fecha y participantes:** 13/12 y 14/12/2026. Todo el equipo
- **Propósito de la sesión:** que la documentación del repositorio refleje el estado real del proyecto al 12/12 y siga el formato de las plantillas de UTEC.
- **Cambios realizados y evidencia asociada:**
  - `docs/bitacora.md`: se pasó el registro del equipo en Discord (2/12 a 12/12) a entradas con los ocho campos de `plantillas/bitacora.md`, y se agregó la explicación del Code Tool del 8/12 y del cambio a Basic LLM Chain del 10/12.
  - `docs/pruebas.md`: se completaron las consultas 015, 017, 018 y 019, que figuraban como "Pendiente". La tabla de 001 a 012 se actualizó con la corrida del 12/12 y los resultados esperados de Franco, y la primera corrida (10/12 → 12/12) se conservó como comparación de la mejora. Se agregaron las secciones de la plantilla: Entorno y procedimiento, Comparación de una mejora y Limitaciones.
  - `docs/diseno.md`: se agregaron Problema y alcance y Alternativas consideradas, y se actualizaron el recorrido (nodo Code y Basic LLM Chain), el modelo y el reparto real del trabajo.
  - `README.md`: se agregaro el modelo de `gemini-3.1-flash-lite`, `inbox_dir` como lista, `delay_between_requests` y una sección sobre `chat.py`.
  - `workflow.json`: se reemplazó la versión con AI Agent por el workflow del 12/12 (Basic LLM Chain con Retry On Fail).
  - `docs/evidencias/`: carpeta nueva con los prompts, archivos de estado, workflows, resúmenes y el diagrama de flujo citados en la bitácora y en pruebas.
- **Decisiones y motivos:**
  - Se usa `gemini-3.1-flash-lite`.
  - Se subieron las evidencias al repositorio porque la bitácora citaba archivos que solo estaban en Discord.
  - Donde el registro no tenía un dato, la bitácora dice "no se registró" en lugar de completarlo.
- **Dificultades y cómo se investigaron:**
  - El repositorio tenía documentos desactualizados: el `workflow.json` con AI Agent, las pruebas "Pendiente" y la tabla de 001 a 012 con resultados de la primera corrida.
  - Se compararon fila por fila contra `estado_12_12_exito.json` y `resultados_esperados_001_012.json`.
  - Se encontró que `prompt_anterior.txt` y `prompt_8_12.txt` tienen el mismo texto; se aclaró en la entrada del 8/12.
- **Uso de IA o ayuda externa y cómo se verificó:** se usó Claude para ordenar el registro de Discord en el formato de la plantilla, comparar los resultados contra los JSON y detectar inconsistencias entre documentos (nombres, modelo, URL, rutas). Franco revisó los cambios, aportó los archivos originales y decidió qué versión del workflow subir. Isabel revisó la bitácora y pidió explicar el Code Tool, subir los JSON y seguir la plantilla.
- **Material generado que se corrigió o descartó y motivo:** se descartó una corrección del workflow que limpiaba respuestas envueltas en bloques de código markdown; se subió el workflow del 12/12 tal como se probó, para que coincida con los resultados registrados. También se corrigieron referencias a archivos con nombres viejos.
