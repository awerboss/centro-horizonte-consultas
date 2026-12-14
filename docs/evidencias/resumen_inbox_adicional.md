# Consultas adicionales en `processor.py`

## 1. Objetivo

Que el programa lea también las consultas de `pruebas/inbox_adicional`, además de las de `inbox`, en una misma ejecución.

## 2. Cambios realizados

### 2.1 `config.json`

**Estado: modificado en esta sesión.** `inbox_dir` pasó de ser un texto a una lista de carpetas.

```json
{
  "webhook_url": "http://n8n:5678/webhook/41c49b77-c729-4353-9ac6-69e261f59f5a",
  "inbox_dir": ["inbox", "pruebas/inbox_adicional"],
  "state_file": "data/state.json"
}
```

### 2.2 `processor.py`

**Estado: modificado en esta sesión.** Solo cambió el bloque principal (`if __name__ == "__main__":`). Las funciones `leer_consulta`, `cargar_estados`, `guardar_estados` y `validar_respuesta` quedan sin modificar.

Qué hace el bloque nuevo:

- Recorre las carpetas en el orden de la lista y junta todos los `.txt` en `archivos`.
- Acepta un solo texto en `inbox_dir`, por si el config tiene una única carpeta.
- Si una carpeta no existe, el programa se detiene con un mensaje claro.
- Si dos archivos tienen el mismo nombre en carpetas distintas, usa el primero y avisa.

```python
if __name__ == "__main__":
    raiz = Path(__file__).resolve().parent
    config = json.loads((raiz / "config.json").read_text(encoding="utf-8"))

    # inbox_dir acepta una carpeta (texto) o varias (lista)
    carpetas = config["inbox_dir"]
    if isinstance(carpetas, str):
        carpetas = [carpetas]

    archivos = []
    ids_vistos = set()
    for nombre_carpeta in carpetas:
        carpeta = raiz / nombre_carpeta
        if not carpeta.is_dir():
            raise SystemExit(f"No se encontró la carpeta de consultas: {carpeta}")
        for archivo in sorted(carpeta.glob("*.txt")):
            if archivo.stem in ids_vistos:
                print(f"Aviso: el id {archivo.stem} está repetido en {carpeta}, se omite.")
                continue
            ids_vistos.add(archivo.stem)
            archivos.append(archivo)

    ruta_estado = raiz / config["state_file"]
    estados = cargar_estados(ruta_estado)
    print(f"Consultas encontradas: {len(archivos)}")
    for archivo in archivos:
        if estados.get(archivo.stem, {}).get("status") in ("resolved", "needs_review"):
            continue
        try:
            consulta = leer_consulta(archivo)
            if not consulta["question"]:
                raise ValueError("La consulta está vacía.")
            resultado = call_n8n(config["webhook_url"], consulta)
            validar_respuesta(resultado, archivo.stem)
        except (WebhookError, ValueError, OSError) as error:
            resultado = {
                "id": archivo.stem,
                "status": "error",
                "reason": str(error),
            }
        estados[archivo.stem] = resultado
        guardar_estados(ruta_estado, estados)
        print(archivo.stem, "-", resultado["status"])
```

## 3. Errores que aparecieron y cómo se resolvieron

| Error | Causa | Solución |
|---|---|---|
| `JSONDecodeError: Expecting ',' delimiter` | Faltaba una coma en `config.json` | Agregar la coma al final de la línea anterior |
| `KeyError: 'inbox_dir'` | Se quitó la clave del config, pero el código la seguía buscando | Mantener la clave `inbox_dir` (ahora como lista) |
| `carpetas = raiz / config["inbox_dir"]` | Se unía con `raiz` antes del bucle: fallaba con una lista y no convertía el texto en lista | Usar `carpetas = config["inbox_dir"]`; la unión con `raiz` se hace dentro del bucle |
| Línea duplicada | `estados = cargar_estados(ruta_estado)` aparecía dos veces | Dejar una sola |

## 4. Cómo comprobarlo

1. Verificar que `config.json` tenga la lista en `inbox_dir`.
2. Verificar que exista `pruebas/inbox_adicional` dentro del repositorio.
3. Validar el config con `python3 -m json.tool config.json`.
4. Ejecutar `python3 processor.py`. Debe mostrar `Consultas encontradas: N`, con N igual a las del inbox más las adicionales.
5. Ejecutar de nuevo: las consultas en `resolved` o `needs_review` no deben enviarse otra vez.

## 5. Consideraciones

- **Ids repetidos:** el id es el nombre del archivo sin extensión. Si un archivo adicional se llama igual que uno de `inbox`, comparten id y el segundo se omite. Conviene usar nombres distintos, por ejemplo `adicional_01.txt`.
- **Línea de base del Paso 5:** las doce consultas ya procesadas se omiten y solo se envían las adicionales. Para comparar antes y después de una modificación, volver a ejecutar las doce con `inbox_dir` apuntando solo a `inbox` y sobre una copia o un `state.json` limpio.
- **Nombre de la clave:** `inbox_dir` en singular con una lista adentro puede confundir. Si se mantiene así, aclararlo en el README.

## 6. Pendiente

- Ejecutar `python3 processor.py` y confirmar el total de consultas.
- Actualizar `config.example.json` con el mismo formato.
- Actualizar el README: `inbox_dir` acepta una o varias carpetas.
- Registrar los resultados de las consultas adicionales en `docs/pruebas.md`.
