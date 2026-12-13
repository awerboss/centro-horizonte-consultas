# Bitácora del equipo

## 1 de diciembre de 2026 · Primer día con GitHub

Hoy armé un repositorio privado para que Franco, Isabel y yo tengamos los archivos del proyecto en un mismo lugar. Lo llamé [centro-horizonte-consultas](https://github.com/awerboss/centro-horizonte-consultas). Conecté la carpeta de mi computadora con GitHub para subir el material inicial de UTEC, el diseño y esta bitácora.

Subí los archivos y comprobé que en GitHub aparecía la misma versión que tenía en mi computadora. El primer commit quedó en la rama `main` con el identificador `412c3fe`.

Después invité a Franco y a Balam como colaboradores y les avisé por Discord.

Maxi
Bitácora del equipo
Integrantes y acuerdos
Maximiliano Bentancor (Maxi): repositorio en GitHub, procesador Python (processor.py) y pruebas del procesador.
Isabel Sáez (Balam): entorno local (Docker, n8n, Python), credencial de Gemini y workflow de n8n.
Franco: diagrama de flujo, resultados esperados de las consultas y comparación con los resultados obtenidos.
Coordinación por Discord, con reuniones generales del equipo. Revisión entre pares: Isabel comparte cada versión del workflow para que Maxi la pruebe desde Python; Maxi e Isabel comparten los archivos de estado JSON para que Franco los compare a mano con los resultados esperados; los cambios de código se suben por pull request y se prueban de nuevo antes de aprobarlos.

Registro de trabajo
2/12 · Preparación del entorno (Isabel)
Propósito: dejar funcionando el entorno local.
Cambios y evidencia: se verificó la instalación de Docker (ya estaba en la versión necesaria) y se instaló Python 3 desde la web oficial. Se levantó n8n, se verificó la versión y se revisó la documentación. n8n quedó configurado y funcionando en local.
Decisiones y motivos: a la mañana no se configuró todavía la API key de Gemini, para aprovechar mejor los 15 días de acceso. A las 20:04 se configuró la API key de Gemini en el n8n local.
2/12 · Repositorio y material inicial (Maxi)
Cambios y evidencia: se creó el repositorio privado en GitHub (centro-horizonte-consultas) y se subió el material de UTEC, el primer borrador del diseño y la bitácora. Se invitó a Franco y a Isabel como colaboradores.
2/12 · Reunión general y diagrama de flujo (todo el equipo, 19:30 a 21:30)
Propósito: acordar el recorrido de una consulta por el sistema.
Cambios y evidencia: Franco realizó el diagrama de flujo a partir de los pasos que trabajó Maxi:
Paso	Figura	Texto dentro de la figura	Hacia dónde sigue
1	Rectángulo	Python lee una consulta de inbox/	Al paso 2
2	Rombo	¿La consulta ya está finalizada?	Sí → pasar al siguiente archivo. No → paso 3
3	Rectángulo	Python envía el ID y la pregunta al Webhook de n8n	Al paso 4
4	Rectángulo	n8n lee knowledge_base.md y envía el documento y la pregunta a Gemini	Al paso 5
5	Rectángulo	Gemini propone una respuesta o explica por qué requiere revisión humana	Al paso 6
6	Rectángulo	n8n devuelve el resultado a Python	Al paso 7
7	Rectángulo	Python valida el resultado y guarda el estado en JSON	Pasar al siguiente archivo
2/12 · Tarea 2: avance del procesador Python (Maxi)
Cambios y evidencia: se probó processor.py con una sola consulta y luego se ajustó para leer todos los .txt de la carpeta indicada en la configuración, usando el nombre del archivo como identificador. Se agregaron nueve consultas de prueba (una en inglés, una con errores de escritura, una incompleta, una fuera de tema, un archivo vacío y uno con solo espacios). Al ejecutar dos veces, el vacío y el de solo espacios quedaron como error en el JSON, sin duplicarse.
Se completó la validación de las respuestas del Webhook: se probaron 2 respuestas válidas y 9 inválidas (entre ellas una con ID incorrecto y otra con fuentes repetidas). El procesador aceptó las válidas y rechazó las inválidas.
Próximos pasos: conectar el procesador al Webhook y comprobar que las respuestas queden guardadas en el archivo de estado.
4/12 · Tarea 2: pruebas locales del procesador (Maxi)
Cambios y evidencia: con el inbox vacío, el procesador terminó sin enviar consultas. Con un archivo de estado con JSON inválido, informó el problema y conservó el archivo original. Se simuló una falla de conexión con consulta_013: quedó con estado error y el motivo registrado. Resultados anotados en docs/pruebas.md; se agregaron al README.md los pasos para configurar y ejecutar el procesador.
4/12 · Primera versión del workflow de n8n (Isabel)
Cambios y evidencia: se armó el workflow con estos nodos: Webhook (POST, "Using 'Respond to Webhook' node"), Read/Write Files from Disk para leer knowledge_base.md, Extract from File para pasarlo a texto, Gemini con el prompt y Respond to Webhook.
Primer prompt, rudimentario: pregunta, id y documentación tomados de los nodos anteriores, con la instrucción de usar solo la documentación y responder resolved o needs_review explicando el motivo.
Próximos pasos: revisar el prompt, definir las opciones del AI Agent, decidir si se agregan Tools o Memory y terminar de configurar el último nodo.
6/12 · Pruebas del workflow con la consulta 001 (Isabel)
Dificultades y cómo se resolvieron:
PowerShell recibía myField: value. Causa: Respond to Webhook conservaba el cuerpo de ejemplo por defecto. Solución: reemplazarlo por la salida del AI Agent.
El AI Agent devolvía texto libre en lugar del JSON del contrato. Causa: el prompt no definía el formato de salida. Solución: incluir en el prompt y en el System Message la política de respuesta, el contrato de seis campos, los valores permitidos y la instrucción de responder solo con JSON.
Error "Invalid JSON in 'Response Body' field". Causa: el campo estaba en modo Fixed y n8n tomaba {{ ... }} como texto literal. Solución: pasarlo a Expression con {{ JSON.parse($json.output) }} y Respond With: JSON.
Luego se probó con la consulta 013 en local y se pasó una copia de workflow.json a Maxi.
Uso de IA: se usó Claude para depurar la configuración del workflow y los comandos de PowerShell, y para redactar el prompt. Pendiente revisar los prompts a mano contra los requerimientos.
6/12 · Primera prueba de Python con n8n (Maxi)
Cambios y evidencia: se importó el workflow.json de Isabel, se configuró la credencial de Gemini y se preparó una carpeta solo con consulta_013.
Dificultades: el primer intento devolvió 404. Se revisó la URL de prueba y se ejecutó con el flujo escuchando. La consulta pasó de error a resolved en data/estado_webhook.json (Herramientas Digitales dura seis semanas, fuente cursos). Dos ejecuciones más con el mismo estado la omitieron por estar resuelta. Registrado en docs/pruebas.md.
7/12 · Resultados esperados 001 a 012 (Franco)
Cambios y evidencia: se redactó el resultado esperado de las consultas 001 a 012, contrastado con knowledge_base.md, y se agregó la tabla a docs/pruebas.md.
Uso de IA: se usó Claude para redactar la tabla; los resultados se verificaron a mano contra la documentación del Centro Horizonte.
7/12 · Corrida completa con las 12 consultas (Isabel)
Cambios y evidencia: se corrió el flujo con las 12 consultas originales y se compartió el JSON para comparar con lo esperado.
Dificultades: la prueba se hizo desde VS Code dentro de Docker, en un contenedor distinto al de n8n. Se resolvió con docker network connect a la red de n8n; http://n8n:5678/healthz respondió ok y en la URL se reemplazó localhost por n8n.
Nota de la mentoría: "Antes de guardar en archivo de estado, se puede hacer una validación más; se puede atajar en n8n o en Python con validaciones". Pendiente de revisar.
Próximos pasos: nuevas pruebas guardando copias para comparar; reintento de consultas en error; casos de consulta vacía, respuesta que incumple el contrato, estado corrupto y fallo de conexión; actualizar el prompt en el n8n de Docker; crear nuevas preguntas; documentación.
7/12 · Segunda corrida y pruebas adicionales (Maxi)
Cambios y evidencia: en la primera corrida coincidieron 10 de 12 estados. La 010 y la 011 quedaron resolved aunque faltaba confirmar el pago en cuotas y los cursos presenciales de enero.
Decisión y motivo: se ajustó el prompt para derivar la consulta completa a revisión si falta un dato necesario para cualquier parte. Con un estado nuevo coincidieron los 12 estados (010 y 011 en needs_review, con motivo). Una ejecución más omitió las 12 finalizadas.
Casos propios: 013 (en inglés) y 014 (nombre del curso mal escrito) devolvieron seis semanas con fuente cursos; 016 (Saturno) se derivó por fuera de alcance.
8/12 · Prompt actualizado y errores 500 (Isabel, Maxi, Franco)
Cambios y evidencia: se cargó en n8n el prompt modificado por Maxi (se guardaron prompt_anterior.txt y prompt_8_12.txt). Corresponde a la modificación justificada de la tarea 5.
Dificultades: al volver a correr, varias consultas dieron Error 500 en el nodo de Gemini. Las canceladas esperaron alrededor de 1 minuto: el tiempo de espera de n8n es 60 s y el de Python 90 s. Volver al prompt anterior no cambió mucho, así que se mantuvo el nuevo.
Se probó otro ajuste del prompt (prompt_8_12_ajuste2.txt) y se pasó el JSON a Franco para comparar.
Se configuró un Code Tool y se cambió el User Message del AI Agent (state(prueba8_12_codetool).json). Franco lo compara a mano con los resultados esperados.
Uso de IA: se usó Claude para interpretar el código de error 500.
10/12 · Cambio de AI Agent a Basic LLM Chain (Isabel)
Dificultad: el 9/12 la ejecución daba "El ID de la respuesta no coincide con el de la consulta" (state_error_IDnocoincide.json).
Cambios: se reemplazó el AI Agent por un Basic LLM Chain y se movió el nodo Code antes. Llevó varios intentos. Evidencia: Workflow_10_12.json y cambios_workflow_10_12.md, que separa lo modificado a partir de la revisión con Claude de las decisiones propias del equipo.
11/12 · Lectura de inbox y pruebas/inbox_adicional (Isabel)
Cambios: pull request en GitHub para que processor.py lea como lista las carpetas inbox y pruebas/inbox_adicional; config.example.json se actualizó en consecuencia. Probado en local; se acordó volver a probar antes de aprobar el pull request. Resumen en resumen_inbox_adicional.md.
Evidencia: video del flujo con ambos grupos de preguntas y video del chat funcionando (chat.py).
Dificultad: al final de la corrida apareció "The service is receiving too many requests from you" en el Basic LLM Chain: límite de cuota de Gemini (HTTP 429, 15 pedidos por minuto en el plan gratuito).
12/12 · Solución al límite de cuota (Isabel)
Cambios: en n8n, Basic LLM Chain con Retry On Fail (3 intentos, 5000 ms). En processor.py, lectura validada de delay_between_requests y time.sleep después de cada consulta enviada, más un mensaje para las omitidas. config.example.json y config.json con "delay_between_requests": 5.
Decisiones y motivos: se combinaron dos capas, el reintento en n8n (reacciona al error) y la pausa en Python (lo previene). Pausa: 60 ÷ 15 = 4 s mínimos, se tomó 5 s de margen. La IA sugería 10 s de espera en el reintento, pero n8n tiene un tope de 5000 ms, así que se apoyó en la pausa de Python. La pausa solo se aplica a consultas enviadas, después de guardar el estado.
Material de IA corregido o descartado: la primera implementación falló; se volvió a la versión de GitHub para reaplicar la pausa sobre una base limpia. git pull solo no descartaba los cambios locales: hizo falta git restore.
Resultado: primero se probó solo con el retry de n8n (state(prueba12_12_error500menor,retryn8n).json). Con las dos capas (state(éxito_12_12).json): 21 consultas procesadas sin 429 ni 500; 11 resolved, 8 needs_review y 2 error (020 y 021, las consultas vacías, que es el comportamiento esperado). La 016 ya no falla por cuota. Se conserva la modificación.
Evidencia: video de processor.py funcionando.
