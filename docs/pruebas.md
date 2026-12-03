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
| 020 | Archivo de cero bytes | error local con motivo comprensible, sin llamada a n8n. | Pendiente | Pendiente |
| 021 | Archivo que contiene solo espacios | Mismo resultado que 020. | Pendiente | Pendiente |

Al ejecutar, registrar por separado si el JSON cumple el contrato y si el contenido y las fuentes respaldan la decisión. Para comprobar persistencia, repetir con el mismo archivo de estado y revisar las ejecuciones de n8n. Las finalizadas se omiten y los errores locales de entrada se vuelven a evaluar sin envío.
