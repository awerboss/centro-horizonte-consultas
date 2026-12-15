# Presentación · Centro Horizonte

Presentación: https://canva.link/0dd81yotpe2e1r2

## Demo

La demo se muestra con el video de la ejecución del 12/12 (21 consultas: 11 `resolved`, 8 `needs_review`, 2 `error`).

- **Consulta resuelta:** `consulta_001`, categoría `cursos`, con fuente `cursos`.
- **Consulta derivada a revisión humana:** `consulta_018`, pide aprobar un convenio empresarial, lo que requiere gestión humana.
- **Fallo técnico y recuperación:** el 12/12 Gemini devolvía error 429 por superar 15 pedidos por minuto. Se agregó una pausa de 5 s entre consultas (`delay_between_requests`) y el reintento en n8n (Retry On Fail), y la ejecución completa terminó sin ese error. Las consultas `020` y `021` quedan en `error` a propósito porque están vacías.

Para reproducirla, seguir los pasos de ejecución del [README](../README.md).
