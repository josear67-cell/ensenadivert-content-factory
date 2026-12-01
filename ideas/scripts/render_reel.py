import argparse
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

import imageio.v2 as imageio
import numpy as np
from PIL import Image, ImageDraw, ImageFont


RAIZ = Path(__file__).resolve().parents[2]
CARPETA_PLANES = RAIZ / "borradores_ia"
CARPETA_VIDEOS = RAIZ / "reels"

ANCHO = 720
ALTO = 1280
FPS = 24
DURACION = 15

WEB = "www.ensenadivert.com"
TELEFONO = "652 364 017"

FONDO = (255, 249, 238)
TEXTO = (39, 61, 69)
CORAL = (236, 117, 100)
AMARILLO = (248, 197, 83)
AZUL = (111, 174, 193)
VERDE = (126, 181, 143)
LILA = (173, 151, 199)
COLORES = [CORAL, AMARILLO, AZUL, VERDE, LILA]


def crear_slug(texto):
    texto = unicodedata.normalize("NFKD", texto)
    texto = texto.encode("ascii", "ignore").decode("ascii")
    texto = re.sub(r"[^a-zA-Z0-9]+", "_", texto)
    return texto.strip("_").lower()


def cargar_fuente(tamano):
    rutas = [
        "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/Library/Fonts/Arial.ttf",
    ]

    for ruta in rutas:
        try:
            return ImageFont.truetype(ruta, tamano)
        except OSError:
            pass

    return ImageFont.load_default()


def envolver_texto(texto, fuente, ancho_maximo):
    dibujo = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    palabras = texto.split()
    lineas = []
    linea_actual = ""

    for palabra in palabras:
        prueba = f"{linea_actual} {palabra}".strip()
        caja = dibujo.textbbox((0, 0), prueba, font=fuente)
        ancho = caja[2] - caja[0]

        if ancho <= ancho_maximo or not linea_actual:
            linea_actual = prueba
        else:
            lineas.append(linea_actual)
            linea_actual = palabra

    if linea_actual:
        lineas.append(linea_actual)

    return lineas


def dibujar_bloque_texto(
    dibujo,
    texto,
    y,
    fuente,
    ancho_maximo=600,
    color=TEXTO,
):
    lineas = envolver_texto(texto, fuente, ancho_maximo)
    alto_linea = fuente.size + 14
    alto_total = len(lineas) * alto_linea
    y_actual = y - alto_total // 2

    for linea in lineas:
        caja = dibujo.textbbox((0, 0), linea, font=fuente)
        ancho = caja[2] - caja[0]
        x = (ANCHO - ancho) // 2
        dibujo.text((x, y_actual), linea, font=fuente, fill=color)
        y_actual += alto_linea


def dibujar_icono(imagen, elemento, cx, cy, tamano, progreso, movimiento):
    if movimiento == "aparecer":
        escala = 0.70 + 0.30 * progreso
    elif movimiento == "pulso":
        escala = 0.92 + 0.08 * math.sin(progreso * math.pi)
    else:
        escala = 0.82 + 0.18 * progreso

    s = tamano * escala
    color = COLORES[int(progreso * 4) % len(COLORES)]
    ancho_trazo = max(6, int(s * 0.045))

    capa = Image.new("RGBA", (ANCHO, ALTO), (0, 0, 0, 0))
    trazo = ImageDraw.Draw(capa)

    if elemento == "nota_musical":
        trazo.ellipse(
            (cx - s * 0.38, cy + s * 0.12, cx - s * 0.08, cy + s * 0.37),
            fill=color,
        )
        trazo.ellipse(
            (cx + s * 0.08, cy + s * 0.02, cx + s * 0.38, cy + s * 0.27),
            fill=color,
        )
        trazo.line(
            (cx - s * 0.08, cy + s * 0.24, cx - s * 0.08, cy - s * 0.40),
            fill=color,
            width=ancho_trazo,
        )
        trazo.line(
            (cx + s * 0.38, cy + s * 0.14, cx + s * 0.38, cy - s * 0.50),
            fill=color,
            width=ancho_trazo,
        )
        trazo.line(
            (cx - s * 0.08, cy - s * 0.40, cx + s * 0.38, cy - s * 0.50),
            fill=color,
            width=ancho_trazo,
        )

    elif elemento == "instrumento":
        trazo.ellipse(
            (cx - s * 0.30, cy - s * 0.08, cx + s * 0.20, cy + s * 0.48),
            fill=color,
        )
        trazo.ellipse(
            (cx - s * 0.20, cy - s * 0.32, cx + s * 0.10, cy + s * 0.10),
            fill=color,
        )
        trazo.rounded_rectangle(
            (cx - s * 0.02, cy - s * 0.72, cx + s * 0.11, cy + s * 0.16),
            radius=int(s * 0.04),
            fill=TEXTO,
        )
        trazo.line(
            (cx + s * 0.02, cy - s * 0.66, cx + s * 0.02, cy + s * 0.36),
            fill=FONDO,
            width=max(2, int(s * 0.012)),
        )

    elif elemento == "pincel":
        trazo.line(
            (cx - s * 0.36, cy + s * 0.35, cx + s * 0.26, cy - s * 0.32),
            fill=TEXTO,
            width=max(12, int(s * 0.12)),
        )
        trazo.polygon(
            [
                (cx + s * 0.20, cy - s * 0.26),
                (cx + s * 0.39, cy - s * 0.47),
                (cx + s * 0.30, cy - s * 0.13),
            ],
            fill=color,
        )
        trazo.ellipse(
            (cx - s * 0.45, cy + s * 0.24, cx - s * 0.20, cy + s * 0.49),
            fill=AMARILLO,
        )

    elif elemento == "probetas":
        for desplazamiento, color_tubo in [(-0.25, AZUL), (0.18, CORAL)]:
            x = cx + s * desplazamiento
            trazo.line(
                (x - s * 0.10, cy - s * 0.42, x - s * 0.10, cy + s * 0.19),
                fill=TEXTO,
                width=ancho_trazo,
            )
            trazo.line(
                (x + s * 0.10, cy - s * 0.42, x + s * 0.10, cy + s * 0.19),
                fill=TEXTO,
                width=ancho_trazo,
            )
            trazo.arc(
                (x - s * 0.10, cy + s * 0.04, x + s * 0.10, cy + s * 0.34),
                start=0,
                end=180,
                fill=TEXTO,
                width=ancho_trazo,
            )
            trazo.line(
                (x - s * 0.07, cy + s * 0.18, x + s * 0.07, cy + s * 0.18),
                fill=color_tubo,
                width=ancho_trazo,
            )
            trazo.line(
                (x - s * 0.10, cy - s * 0.42, x + s * 0.10, cy - s * 0.42),
                fill=TEXTO,
                width=ancho_trazo,
            )

    elif elemento == "libro":
        trazo.rounded_rectangle(
            (cx - s * 0.48, cy - s * 0.34, cx - s * 0.02, cy + s * 0.38),
            radius=int(s * 0.05),
            fill=AZUL,
        )
        trazo.rounded_rectangle(
            (cx + s * 0.02, cy - s * 0.34, cx + s * 0.48, cy + s * 0.38),
            radius=int(s * 0.05),
            fill=CORAL,
        )
        trazo.line(
            (cx, cy - s * 0.30, cx, cy + s * 0.36),
            fill=FONDO,
            width=max(4, int(s * 0.035)),
        )

    elif elemento == "estrella":
        puntos = []

        for i in range(10):
            angulo = -math.pi / 2 + i * math.pi / 5
            radio = s * (0.48 if i % 2 == 0 else 0.21)
            puntos.append(
                (
                    cx + math.cos(angulo) * radio,
                    cy + math.sin(angulo) * radio,
                )
            )

        trazo.polygon(puntos, fill=color)

    else:
        trazo.ellipse(
            (cx - s * 0.30, cy - s * 0.30, cx + s * 0.30, cy + s * 0.30),
            fill=AZUL,
        )
        trazo.ellipse(
            (cx - s * 0.12, cy - s * 0.12, cx + s * 0.12, cy + s * 0.12),
            fill=AMARILLO,
        )

    if movimiento == "giro_suave":
        angulo = 7 * math.sin(progreso * 2 * math.pi)
        capa = capa.rotate(
            angulo,
            resample=Image.Resampling.BICUBIC,
            center=(cx, cy),
        )

    imagen.paste(capa, (0, 0), capa)


def crear_frame(datos, escenas, segundo):
    imagen = Image.new("RGB", (ANCHO, ALTO), FONDO)
    dibujo = ImageDraw.Draw(imagen)

    dibujo.rounded_rectangle(
        (36, 36, ANCHO - 36, ALTO - 36),
        radius=42,
        outline=AZUL,
        width=5,
    )
    dibujo.ellipse((48, 190, 94, 236), fill=AMARILLO)
    dibujo.ellipse((ANCHO - 100, 510, ANCHO - 54, 556), fill=LILA)
    dibujo.ellipse((85, 1050, 135, 1100), fill=CORAL)

    if segundo < 3:
        indice_escena = 0
        elemento_texto = datos["actividad"]
        y_icono = 440
        y_texto = 790
        fuente_texto = cargar_fuente(54)
    elif segundo < 10:
        indice_escena = 1
        elemento_texto = datos["mensaje_base"]
        y_icono = 390
        y_texto = 790
        fuente_texto = cargar_fuente(43)
    elif segundo < 13:
        indice_escena = 2
        elemento_texto = datos["cta"]
        y_icono = 410
        y_texto = 790
        fuente_texto = cargar_fuente(52)
    else:
        indice_escena = 2
        elemento_texto = ""
        y_icono = 0
        y_texto = 0
        fuente_texto = cargar_fuente(44)

    escena = escenas[indice_escena]
    inicio = [0, 3, 10][indice_escena]
    fin = [3, 10, 13][indice_escena]
    progreso = min(1.0, max(0.0, (segundo - inicio) / (fin - inicio)))

    if segundo < 13:
        elemento = escena["elemento"]
        movimiento = escena["movimiento"]

        if movimiento == "deslizar":
            desplazamiento_x = int((1 - progreso) * 90)
        else:
            desplazamiento_x = 0

        dibujar_icono(
            imagen,
            elemento,
            ANCHO // 2 + desplazamiento_x,
            y_icono,
            250,
            progreso,
            movimiento,
        )
        dibujar_bloque_texto(
            dibujo,
            elemento_texto,
            y_texto,
            fuente_texto,
        )
    else:
        dibujo.text(
            (ANCHO // 2, 430),
            "Enseñadivert",
            font=cargar_fuente(58),
            fill=TEXTO,
            anchor="mm",
        )
        dibujo.text(
            (ANCHO // 2, 590),
            WEB,
            font=cargar_fuente(36),
            fill=TEXTO,
            anchor="mm",
        )
        dibujo.text(
            (ANCHO // 2, 660),
            TELEFONO,
            font=cargar_fuente(36),
            fill=TEXTO,
            anchor="mm",
        )

    return np.asarray(imagen)


def main():
    parser = argparse.ArgumentParser(
        description="Renderiza un reel vertical desde un plan visual JSON."
    )
    parser.add_argument(
        "actividad",
        help='Nombre exacto de la actividad, por ejemplo "Guitarra".',
    )
    argumentos = parser.parse_args()

    slug = crear_slug(argumentos.actividad)
    archivo_plan = CARPETA_PLANES / slug / "plan_visual.json"

    if not archivo_plan.exists():
        print(
            f"No encuentro {archivo_plan}. "
            "Ejecuta primero generar_reel_ia.py para esta actividad.",
            file=sys.stderr,
        )
        return 1

    datos = json.loads(archivo_plan.read_text(encoding="utf-8"))
    escenas = datos.get("plan_visual", {}).get("escenas", [])

    if len(escenas) != 3:
        print(
            "El plan visual debe contener exactamente 3 escenas.",
            file=sys.stderr,
        )
        return 1

    CARPETA_VIDEOS.mkdir(parents=True, exist_ok=True)
    archivo_video = CARPETA_VIDEOS / f"{slug}.mp4"

    try:
        with imageio.get_writer(
            str(archivo_video),
            fps=FPS,
            codec="libx264",
            quality=8,
            macro_block_size=1,
        ) as escritor:
            total_frames = FPS * DURACION

            for numero_frame in range(total_frames):
                segundo = numero_frame / FPS
                frame = crear_frame(datos, escenas, segundo)
                escritor.append_data(frame)

    except Exception as error:
        print(f"No se pudo renderizar el vídeo: {error}", file=sys.stderr)
        return 1

    print(f"Vídeo creado: {archivo_video.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
    raise SystemExit(main())
