
import json
from pathlib import Path
from uuid import uuid4

from processor import (
    leer_consulta,
    cargar_estados,
    guardar_estados,
    validar_respuesta,
)
from http_client import call_n8n, WebhookError


def iniciar_chat():
    raiz = Path(__file__).resolve().parent

    config = json.loads(
        (raiz / "config.json").read_text(encoding="utf-8")
    )

    # El chat guarda sus consultas y resultados aparte para no mezclarlos con el lote.
    carpeta = raiz / "inbox_chat"
    carpeta.mkdir(exist_ok=True)

    ruta_estado = raiz / "data/estado_chat.json"
    estados = cargar_estados(ruta_estado)

    print("=" * 45)
    print("           CENTRO HORIZONTE")
    print("          Asistente de consultas")
    print("=" * 45)
    print("Escribí 'salir' para finalizar.")

    while True:
        pregunta = input("\nConsulta: ").strip()

        if pregunta.lower() == "salir":
            print("Gracias por utilizar Centro Horizonte.")
            break

        if not pregunta:
            print("Ingresá una consulta válida.")
            continue

        # Cada pregunta recibe un ID propio para asociar el TXT con su respuesta.
        identificador = f"consulta_chat_{uuid4().hex}"
        archivo = carpeta / f"{identificador}.txt"

        archivo.write_text(pregunta, encoding="utf-8")

        print("\nProcesando consulta...")

        try:
            # El chat reutiliza el mismo cliente y la misma validación que el procesador
            # por lote.
            consulta = leer_consulta(archivo)

            resultado = call_n8n(
                config["webhook_url"], consulta
            )

            validar_respuesta(resultado, identificador)

        except (WebhookError, ValueError, OSError) as error:
            resultado = {
                "id": identificador,
                "status": "error",
                "reason": str(error),
            }

        estados[identificador] = resultado
        guardar_estados(ruta_estado, estados)

        print("\n" + "-" * 45)
        print("Estado:", resultado["status"])

        if resultado["status"] == "resolved":
            print("Respuesta:", resultado["answer"])
        else:
            print("Motivo:", resultado["reason"])

        if resultado.get("category"):
            print("Categoría:", resultado["category"])

        if resultado.get("sources"):
            print("Fuentes:", ", ".join(resultado["sources"]))

        print("-" * 45)


if __name__ == "__main__":
    iniciar_chat()
