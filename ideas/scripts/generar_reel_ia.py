import argparse
import csv
import json
import os
import re
import sys
import time
import unicodedata
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


RAIZ = Path(__file__).resolve().parents[2]
CSV_IDEAS = RAIZ / "ideas" / "ideas.csv"
CARPETA_SALIDA = RAIZ / "borradores_ia"

COLUMNAS_NECESARIAS = {
    "categoria",
    "actividad",
    "edad",
    "enfoque",
    "razon_practica",
    "valor_cultural",
    "mensaje_base",
    "cta",
}

ELEMENTOS_PERMITIDOS = {
    "formas",
    "nota_musical",
    "instrumento",
    "pincel",
    "probetas",
    "libro",
    "estrella",
}

MOVIMIENTOS_PERMITIDOS = {
    "aparecer",
    "deslizar",
    "pulso",
    "giro_suave",
}

ESQUEMA_RESPUESTA = {
    "type": "OBJECT",
    "properties": {
        "descripcion_visual": {
            "type": "STRING",
        },
        "escenas": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "elemento": {
                        "type": "STRING",
                        "enum": sorted(ELEMENTOS_PERMITIDOS),
                    },
                    "movimiento": {
                        "type": "STRING",
                        "enum": sorted(MOVIMIENTOS_PERMITIDOS),
                    },
                },
                "required": ["elemento", "movimiento"],
            },
        },
    },
    "required": ["descripcion_visual", "escenas"],
}


def crear_slug(texto):
    texto = unicodedata.normalize("NFKD", texto)
    texto = texto.encode("ascii", "ignore").decode("ascii")
    texto = re.sub(r"[^a-zA-Z0-9]+", "_", texto)
    return texto.strip("_").lower()


def buscar_actividad(nombre):
    if not CSV_IDEAS.exists():
        raise FileNotFoundError(f"No se encuentra el CSV: {CSV_IDEAS}")

    with CSV_IDEAS.open(
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as archivo:
        lector = csv.DictReader(archivo)
        columnas = set(lector.fieldnames or [])
        faltantes = COLUMNAS_NECESARIAS - columnas

        if faltantes:
            lista = ", ".join(sorted(faltantes))
            raise ValueError(f"Faltan columnas en ideas.csv: {lista}")

        filas = list(lector)

    for fila in filas:
        actividad_csv = (fila.get("actividad") or "").strip()

        if actividad_csv.casefold() == nombre.strip().casefold():
            return {
                columna: (fila.get(columna) or "").strip()
                for columna in COLUMNAS_NECESARIAS
            }

    actividades = sorted(
        (fila.get("actividad") or "").strip()
        for fila in filas
        if fila.get("actividad")
    )
    disponibles = ", ".join(actividades)

    raise ValueError(
        f"No encuentro la actividad '{nombre}'. "
        f"Actividades disponibles: {disponibles}"
    )


def validar_plan(plan):
    if not isinstance(plan, dict):
        raise ValueError("La respuesta de Gemini no es un objeto JSON.")

    descripcion = plan.get("descripcion_visual")
    escenas = plan.get("escenas")

    if not isinstance(descripcion, str):
        raise ValueError("El plan no incluye una descripción visual válida.")

    if not isinstance(escenas, list) or len(escenas) != 3:
        raise ValueError(
            "El plan de Gemini debe contener exactamente 3 escenas."
        )

    for numero, escena in enumerate(escenas, start=1):
        if not isinstance(escena, dict):
            raise ValueError(
                f"La escena {numero} no tiene el formato esperado."
            )

        if escena.get("elemento") not in ELEMENTOS_PERMITIDOS:
            raise ValueError(
                f"Elemento gráfico no permitido en la escena {numero}."
            )

        if escena.get("movimiento") not in MOVIMIENTOS_PERMITIDOS:
            raise ValueError(
                f"Movimiento no permitido en la escena {numero}."
            )

    return plan


def pedir_plan_visual(datos):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError(
            "Falta GEMINI_API_KEY. "
            "Guárdala como secreto de GitHub Actions."
        )

    modelo = os.environ.get("GEMINI_MODEL", "gemini-3.7-flash")
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"{modelo}:generateContent"
    )

    instrucciones = f"""
Diseña el plan visual de una animación vertical breve para redes sociales.

Usa formas e iconos vectoriales sencillos.
No incluyas niños, personas, caras, fotografías ni imágenes realistas.
No inventes promesas ni añadas texto para poner en pantalla.
No reescribas los textos aprobados.
Tu respuesta solo debe decidir elementos gráficos y movimientos suaves.

Devuelve exactamente 3 escenas visuales.

Para cada escena, elige un elemento de esta lista:
{", ".join(sorted(ELEMENTOS_PERMITIDOS))}

Y un movimiento de esta lista:
{", ".join(sorted(MOVIMIENTOS_PERMITIDOS))}

Datos de la actividad:
Actividad: {datos["actividad"]}
Categoría: {datos["categoria"]}
Enfoque: {datos["enfoque"]}
Edad: {datos["edad"]}
Razón práctica: {datos["razon_practica"]}
Valor cultural: {datos["valor_cultural"]}

Texto aprobado que el vídeo deberá respetar sin modificar:
{datos["mensaje_base"]}

Llamada a la acción aprobada que deberá respetar sin modificar:
{datos["cta"]}
"""

    cuerpo = {
        "contents": [
            {
                "parts": [
                    {"text": instrucciones},
                ],
            },
        ],
        "generationConfig": {
            "responseMimeType": "application/json",
            "responseJsonSchema": ESQUEMA_RESPUESTA,
            "temperature": 0.4,
        },
    }

    datos_solicitud = json.dumps(cuerpo).encode("utf-8")
    codigos_reintentables = {500, 502, 503, 504}
    max_intentos = 4
    resultado = None

    for intento in range(1, max_intentos + 1):
        solicitud = Request(
            url,
            data=datos_solicitud,
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": api_key,
            },
            method="POST",
        )

        try:
            with urlopen(solicitud, timeout=120) as respuesta:
                resultado = json.loads(respuesta.read().decode("utf-8"))
            break

        except HTTPError as error:
            detalle = error.read().decode("utf-8", errors="replace")

            if error.code not in codigos_reintentables:
                raise RuntimeError(
                    f"Gemini respondió con HTTP {error.code}: {detalle}"
                ) from error

            if intento == max_intentos:
                raise RuntimeError(
                    f"Gemini siguió respondiendo con HTTP {error.code} "
                    f"después de {max_intentos} intentos: {detalle}"
                ) from error

            espera = 10 * (2 ** (intento - 1))
            print(
                f"Gemini respondió con HTTP {error.code}. "
                f"Reintento {intento + 1}/{max_intentos} "
                f"en {espera} segundos.",
                flush=True,
            )
            time.sleep(espera)

        except (URLError, TimeoutError) as error:
            if intento == max_intentos:
                raise RuntimeError(
                    f"Gemini no respondió tras {max_intentos} intentos: {error}"
                ) from error

            espera = 10 * (2 ** (intento - 1))
            print(
                "Gemini no respondió a tiempo. "
                f"Reintento {intento + 1}/{max_intentos} "
                f"en {espera} segundos.",
                flush=True,
            )
            time.sleep(espera)

    try:
        texto = resultado["candidates"][0]["content"]["parts"][0]["text"]
        plan = json.loads(texto)
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as error:
        raise RuntimeError(
            "Gemini no devolvió un plan JSON válido."
        ) from error

    return validar_plan(plan)


def main():
    parser = argparse.ArgumentParser(
        description="Genera un plan visual para una actividad."
    )
    parser.add_argument(
        "actividad",
        help='Nombre de una actividad del CSV, por ejemplo "Guitarra".',
    )
    argumentos = parser.parse_args()

    try:
        datos = buscar_actividad(argumentos.actividad)
        plan_visual = pedir_plan_visual(datos)

        plan_completo = {
            "actividad": datos["actividad"],
            "categoria": datos["categoria"],
            "enfoque": datos["enfoque"],
            "edad": datos["edad"],
            "mensaje_base": datos["mensaje_base"],
            "cta": datos["cta"],
            "plan_visual": plan_visual,
        }

        carpeta = CARPETA_SALIDA / crear_slug(datos["actividad"])
        carpeta.mkdir(parents=True, exist_ok=True)

        destino = carpeta / "plan_visual.json"
        destino.write_text(
            json.dumps(plan_completo, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

        print(f"Plan visual guardado en: {destino.relative_to(RAIZ)}")

    except (FileNotFoundError, RuntimeError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
