import json
import time
from pathlib import Path
from tempfile import NamedTemporaryFile

from http_client import WebhookError, call_n8n


# El nombre sin .txt identifica la consulta tanto en el webhook como en el registro
# local.
def leer_consulta(archivo):
    return {
        "id": archivo.stem,
        "question": archivo.read_text(encoding="utf-8").strip(),
    }


# Sin registro local, el lote empieza sin historial. Si el registro existe pero no se
# puede leer o es inválido, se frena el lote para no reenviar consultas por accidente.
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


# Se escribe primero en un temporal y luego se reemplaza el estado anterior. Así no se
# sobrescribe directamente el JSON que se usa para retomar el lote.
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


# Este control verifica el contrato con n8n, no la exactitud de lo que respondió Gemini.
def validar_respuesta(respuesta, id_esperado):
    campos = {"id", "category", "status", "answer", "reason", "sources"}
    if not isinstance(respuesta, dict) or not campos.issubset(respuesta):
        raise ValueError("La respuesta debe contener los seis campos requeridos.")

    # El ID debe coincidir para no guardar una respuesta bajo la consulta equivocada.
    if respuesta["id"] != id_esperado:
        raise ValueError("El ID de la respuesta no coincide con el de la consulta.")

    if respuesta["status"] not in ("resolved", "needs_review"):
        raise ValueError("El estado de la respuesta es inválido.")

    # Las categorías y fuentes permitidas mantienen el mismo vocabulario entre Python y n8n.
    fuentes_validas = ("institucion", "cursos", "inscripciones", "calendario", "certificaciones")
    categorias_validas = (*fuentes_validas, "horarios", "fuera_de_alcance")
    if respuesta["category"] not in categorias_validas:
        raise ValueError("La categoría de la respuesta es inválida.")

    fuentes = respuesta["sources"]
    if not isinstance(fuentes, list) or any(fuente not in fuentes_validas for fuente in fuentes):
        raise ValueError("sources debe ser una lista de fuentes permitidas.")
    if len(fuentes) != len(set(fuentes)):
        raise ValueError("sources no admite fuentes repetidas.")

    # Una consulta resuelta debe traer respuesta y fuente. Una derivada no debe traer
    # respuesta, pero sí explicar por qué requiere revisión.
    answer = respuesta["answer"]
    reason = respuesta["reason"]
    if respuesta["status"] == "resolved":
        if not isinstance(answer, str) or not answer.strip() or reason is not None or not fuentes:
            raise ValueError("resolved requiere una respuesta con texto, reason nulo y al menos una fuente.")
    elif answer is not None or not isinstance(reason, str) or not reason.strip():
        raise ValueError("needs_review requiere answer nulo y un motivo con texto.")


# La ejecución por lote arranca solo cuando se corre este archivo directamente.
if __name__ == "__main__":
    # Las rutas parten de la carpeta del script para no depender de dónde se ejecute el
    # comando.
    raiz = Path(__file__).resolve().parent
    config = json.loads((raiz / "config.json").read_text(encoding="utf-8"))
    
    # Se admite una carpeta de entrada o una lista; las dos formas se recorren igual.
    carpetas = config["inbox_dir"]
    if isinstance(carpetas, str):
        carpetas = [carpetas]

    # Si dos archivos tienen el mismo nombre base, solo se toma el primero: ambos
    # compartirían el mismo ID en el registro.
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

    # El estado se recupera antes de iniciar el lote. La pausa se configura aparte y, si
    # falta, vale cero.
    ruta_estado = raiz / config["state_file"]
    estados = cargar_estados(ruta_estado)
    pausa = config.get("delay_between_requests", 0)
    if not isinstance(pausa, (int, float)) or pausa < 0:
        raise SystemExit("delay_between_requests debe ser un número mayor o igual a 0.")

    print(f"Consultas encontradas: {len(archivos)}")
    for archivo in archivos:
        # Resuelta o derivada ya es un resultado para Python: no se llama a n8n otra vez.
        # Derivada sigue pendiente para una persona; un error puede volver a intentarse en otra
        # ejecución.
        if estados.get(archivo.stem, {}).get("status") in ("resolved", "needs_review"):
            print(archivo.stem, "- omitida (ya finalizada)")
            continue
        enviada = False
        try:
            consulta = leer_consulta(archivo)
            # Un TXT vacío se registra como error local: no tiene sentido enviarlo al webhook.
            if not consulta["question"]:
                raise ValueError("La consulta está vacía.")
            # Se marca el intento antes de llamar a n8n para espaciar los envíos incluso cuando
            # falla la llamada.
            enviada = True
            resultado = call_n8n(config["webhook_url"], consulta)
            validar_respuesta(resultado, archivo.stem)
        # Un fallo de lectura, comunicación o validación no equivale a una derivación humana.
        except (WebhookError, ValueError, OSError) as error:
            resultado = {
                "id": archivo.stem,
                "status": "error",
                "reason": str(error),
            }
        # Guardar después de cada consulta permite retomar el lote sin repetir las que ya tienen
        # un resultado.
        estados[archivo.stem] = resultado
        guardar_estados(ruta_estado, estados)
        print(archivo.stem, "-", resultado["status"])
        # La pausa reduce la ráfaga de pedidos y el riesgo de HTTP 429; no reintenta la
        # consulta.
        if enviada:
            time.sleep(pausa)
