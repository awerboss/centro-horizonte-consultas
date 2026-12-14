# Centro Horizonte · Sistema de gestión de consultas

Proyecto final de UTEC. Equipo: Maximiliano Bentancor, Isabel Sáez y Franco Berriel.

Python lee consultas desde archivos de texto y las envía al Webhook de n8n. El workflow lee la base institucional y le pide a Gemini que responda con respaldo en esa documentación o derive la consulta a revisión humana. Python valida el JSON recibido y guarda el resultado por ID. En una nueva ejecución omite las consultas finalizadas y vuelve a intentar las que quedaron en error.

## Configuración y ejecución

1. Abrí una terminal en la raíz del repositorio. Necesitás Python 3.11 o posterior y Docker con Compose. Consultá la [guía de inicio](guia_de_inicio.md) para preparar el entorno.
2. Levantá n8n con `docker compose up -d --wait` y abrí [n8n local](http://localhost:5678). El Compose monta la base institucional en `/files/knowledge/knowledge_base.md`.
3. Importá `workflow.json` desde el editor. En el nodo **Google Gemini Chat Model**, seleccioná o creá una credencial de Gemini. Publicá el workflow y copiá la **Production URL** del nodo Webhook. El workflow usa `gemini-3.1-flash-lite`.
4. En una copia limpia del repo, copiá `config.example.json` a `config.json`. Revisá que `webhook_url` coincida con la URL copiada (el path del Webhook es `41c49b77-c729-4353-9ac6-69e261f59f5a`). `inbox_dir` es la lista de carpetas con consultas, `state_file` indica dónde guardar el JSON y `delay_between_requests` es la pausa en segundos entre consultas enviadas, para no superar el límite de 15 pedidos por minuto de Gemini. Si la URL dice `localhost`, ejecutá Python en la misma computadora que n8n.
5. Ejecutá `python3 processor.py`. Con la configuración de ejemplo, el resultado queda en `data/state.json`.

## Reproducir las pruebas

- **Lote completo.** Con la configuración de ejemplo se procesan las 21 consultas de `inbox` y `pruebas/inbox_adicional` en una sola ejecución.
- **Lote original.** Usá `inbox_dir: ["inbox"]` y un archivo de estado nuevo. Ejecutá el procesador y compará los 12 resultados con la tabla de pruebas. Después repetí con el mismo archivo para comprobar que se omiten las consultas finalizadas.
- **Casos propios.** Usá `inbox_dir: ["pruebas/inbox_adicional"]` y otro archivo de estado. La 013 está en inglés, la 014 tiene un error de escritura y la 016 está fuera de alcance.
- **Fallo y recuperación.** Seguí el guion de la [demo](presentacion/README.md) con su archivo de estado separado.

Tras ajustar el prompt, coincidieron **12 de 12 estados** frente a **10 de 12** en la primera corrida. Ese conteo mide la clasificación. La validación de Python comprueba el formato y la coherencia de los campos. El respaldo de las respuestas en las fuentes se revisa manualmente. La ejecución integrada requiere n8n y acceso a Gemini.

## Modo chat (extra)

`chat.py` permite hacer consultas escribiéndolas en la terminal, sin crear archivos a mano. Usa el mismo `config.json` y el mismo Webhook que el procesador.

1. Con n8n levantado y `config.json` configurado, ejecutá `python3 chat.py` (en PowerShell, `python chat.py`).
2. Escribí una consulta y presioná Enter. El programa muestra el estado, la respuesta o el motivo, la categoría y las fuentes.
3. Escribí `salir` para terminar.

Cada consulta se guarda como `.txt` en `inbox_chat/` (ignorada por Git) y su resultado en `data/estado_chat.json`. Es una extensión del equipo y no forma parte de los requisitos evaluados.

## Documentación

- [Diseño](docs/diseno.md)
- [Bitácora](docs/bitacora.md)
- [Pruebas y comparación](docs/pruebas.md)
- [Guion de presentación y demo](presentacion/README.md)
- [Contrato JSON](especificacion_tecnica.md)
