import json
import time
from pathlib import Path
from tempfile import NamedTemporaryFile

from http_client import WebhookError, call_n8n


def leer_consulta(archivo):
    return {
        "id": archivo.stem,
        "question": archivo.read_text(encoding="utf-8").strip(),
    }


def cargar_estados(ruta):
    try:
        estados = json.loads(ruta.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except (ValueError, OSError) as exc:
        raise SystemExit(f"No se pudo leer el estado {ruta}: {exc}") from exc
    if not isinstance(estados, dict) or not all(
        isinstance(registro, dict) and registro.get("status") in ("resolved", "needs_review", "error")
        for registro in estados.values()
    ):
        raise SystemExit(f"El archivo de estado tiene un formato inválido: {ruta}")
    return estados


def guardar_estados(ruta, estados):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=ruta.parent, delete=False) as archivo:
        temporal = Path(archivo.name)
        try:
            json.dump(estados, archivo, ensure_ascii=False, indent=2)
            archivo.write("\n")
        finally:
            archivo.close()
    try:
        temporal.replace(ruta)
    finally:
        temporal.unlink(missing_ok=True)


def validar_respuesta(respuesta, id_esperado):
    campos = {"id", "category", "status", "answer", "reason", "sources"}
    if not isinstance(respuesta, dict) or not campos.issubset(respuesta):
        raise ValueError("La respuesta debe contener los seis campos requeridos.")

    if respuesta["id"] != id_esperado:
        raise ValueError("El ID de la respuesta no coincide con el de la consulta.")

    if respuesta["status"] not in ("resolved", "needs_review"):
        raise ValueError("El estado de la respuesta es inválido.")

    fuentes_validas = ("institucion", "cursos", "inscripciones", "calendario", "certificaciones")
    categorias_validas = (*fuentes_validas, "horarios", "fuera_de_alcance")
    if respuesta["category"] not in categorias_validas:
        raise ValueError("La categoría de la respuesta es inválida.")

    fuentes = respuesta["sources"]
    if not isinstance(fuentes, list) or any(fuente not in fuentes_validas for fuente in fuentes):
        raise ValueError("sources debe ser una lista de fuentes permitidas.")
    if len(fuentes) != len(set(fuentes)):
        raise ValueError("sources no admite fuentes repetidas.")

    answer = respuesta["answer"]
    reason = respuesta["reason"]
    if respuesta["status"] == "resolved":
        if not isinstance(answer, str) or not answer.strip() or reason is not None or not fuentes:
            raise ValueError("resolved requiere una respuesta con texto, reason nulo y al menos una fuente.")
    elif answer is not None or not isinstance(reason, str) or not reason.strip():
        raise ValueError("needs_review requiere answer nulo y un motivo con texto.")


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parent
    config = json.loads((raiz / "config.json").read_text(encoding="utf-8"))
    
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
    pausa = config.get("delay_between_requests", 0)
    if not isinstance(pausa, (int, float)) or pausa < 0:
        raise SystemExit("delay_between_requests debe ser un número mayor o igual a 0.")

    print(f"Consultas encontradas: {len(archivos)}")
    for archivo in archivos:
        if estados.get(archivo.stem, {}).get("status") in ("resolved", "needs_review"):
            print(archivo.stem, "- omitida (ya finalizada)")
            continue
        enviada = False
        try:
            consulta = leer_consulta(archivo)
            if not consulta["question"]:
                raise ValueError("La consulta está vacía.")
            enviada = True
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
        if enviada:
            time.sleep(pausa)
