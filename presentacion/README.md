# Presentación y demo · Centro Horizonte

## Qué contar

1. **Problema.** Centro Horizonte recibe consultas que a veces pueden responderse con la documentación y otras veces requieren revisión humana.
2. **Solución.** Python lee y registra consultas. n8n carga la base institucional, llama a Gemini y devuelve el resultado. Python valida y guarda el JSON.
3. **Decisión.** Si falta información para una parte de la consulta, se deriva la consulta completa. El ajuste del prompt corrigió los estados de las consultas 010 y 011. La comparación pasó de 10 a 12 estados correctos de 12.
4. **Limitaciones.** El procesador puede verificar el contrato JSON. La pertinencia de las fuentes y la exactitud de la respuesta se evalúan mediante revisión manual.

## Demo en vivo

1. Levantar n8n y abrir el workflow publicado. Anotar la URL de producción antes de hacer el ejercicio.
2. En la raíz del repo, crear `pruebas/webhook` y copiar allí solo `consulta_013.txt` y `consulta_016.txt` desde `pruebas/inbox_adicional`. Revisar que la carpeta tenga esos dos archivos.
3. En `config.json`, apuntar `inbox_dir` a `pruebas/webhook` y `state_file` a un nombre nuevo, por ejemplo `data/estado_demo.json` si todavía no existe.
4. **Simular el fallo.** Poner `http://127.0.0.1:1/webhook/consultas` en `webhook_url` y ejecutar `python3 processor.py`. Abrir el archivo de estado y mostrar `error` con el motivo de conexión.
5. **Recuperar.** Poner la URL de producción en `webhook_url` y volver a ejecutar usando el mismo archivo de estado. Mostrar que la 013 quedó `resolved` con la respuesta de seis semanas y la fuente `cursos`, y que la 016 quedó `needs_review` por estar fuera de alcance.
6. **Confirmar persistencia.** Ejecutar una vez más con el mismo estado. La terminal debe indicar dos consultas encontradas sin mostrar nuevas líneas de procesamiento para esos IDs.

Sugerencia de reparto para el ensayo: Maximiliano explica Python y los estados, Isabel muestra el workflow y Franco presenta la comparación de las pruebas.
