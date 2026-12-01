import json
import math
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from urllib.request import Request, urlopen

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont


RAIZ = Path(__file__).resolve().parents[2]
PLAN = RAIZ / "borradores_ia" / "guitarra" / "plan_visual.json"
README_AUDIO = RAIZ / "assets" / "audio" / "README.md"
CARPETA_VIDEOS = RAIZ / "reels"

ANCHO = 720
ALTO = 1280
FPS = 24
DURACION = 15
VELOCIDAD_AUDIO = 1.6

FONDO = (255, 249, 238)
TEXTO = (39, 61, 69)
CORAL = (236, 117, 100)
AMARILLO = (248, 197, 83)
AZUL = (111, 174, 193)
VERDE = (126, 181, 143)
PIEL = (239, 184, 145)
PELO = (70, 53, 47)
CAMISETA = (111, 174, 193)
PANTALON = (75, 91, 126)
MADERA = (190, 119, 62)
MADERA_CLARA = (229, 174, 112)


def crear_slug(texto):
    texto = unicodedata.normalize("NFKD", texto)
    texto = texto.encode("ascii", "ignore").decode("ascii")
    texto = re.sub(r"[^a-zA-Z0-9]+", "_", texto)
    return texto.strip("_").lower()


def cargar_fuente(tamano, negrita=False):
    if negrita:
        rutas = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
        ]
    else:
        rutas = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "C:/Windows/Fonts/arial.ttf",
        ]

    for ruta in rutas:
        try:
            return ImageFont.truetype(ruta, tamano)
        except OSError:
            pass

    return ImageFont.load_default()


def envolver_texto(texto, fuente, ancho_maximo):
    dibujo = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    lineas = []
    actual = ""

    for palabra in texto.split():
        prueba = f"{actual} {palabra}".strip()
        caja = dibujo.textbbox((0, 0), prueba, font=fuente)

        if caja[2] - caja[0] <= ancho_maximo or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = palabra

    if actual:
        lineas.append(actual)

    return lineas


def dibujar_nota(dibujo, x, y, color, escala=1.0):
    radio = int(10 * escala)
    ancho = max(3, int(5 * escala))

    dibujo.ellipse(
        (x - radio, y - radio // 2, x + radio, y + radio),
        fill=color,
    )
    dibujo.line(
        (x + radio - 2, y, x + radio - 2, y - 42 * escala),
        fill=color,
        width=ancho,
    )
    dibujo.line(
        (x + radio - 2, y - 42 * escala,
         x + radio + 18 * escala, y - 34 * escala),
        fill=color,
        width=ancho,
    )


def dibujar_personaje(imagen, segundo):
    capa = Image.new("RGBA", (ANCHO, ALTO), (0, 0, 0, 0))
    dibujo = ImageDraw.Draw(capa)

    # Taburete y piernas
    dibujo.line((300, 755, 280, 850), fill=TEXTO, width=18)
    dibujo.line((430, 755, 460, 850), fill=TEXTO, width=18)
    dibujo.rounded_rectangle(
        (275, 735, 445, 770),
        radius=14,
        fill=MADERA,
    )
    dibujo.line((330, 700, 300, 790), fill=PANTALON, width=48)
    dibujo.line((400, 700, 445, 790), fill=PANTALON, width=48)
    dibujo.ellipse((263, 776, 325, 810), fill=TEXTO)
    dibujo.ellipse((422, 776, 484, 810), fill=TEXTO)

    # Cuerpo
    dibujo.rounded_rectangle(
        (280, 410, 440, 715),
        radius=65,
        fill=CAMISETA,
        outline=TEXTO,
        width=6,
    )

    # Cuello y cabeza
    dibujo.rounded_rectangle(
        (335, 360, 385, 435),
        radius=18,
        fill=PIEL,
    )
    dibujo.ellipse(
        (285, 205, 435, 365),
        fill=PIEL,
        outline=TEXTO,
        width=6,
    )

    # Pelo sencillo
    dibujo.pieslice(
        (280, 185, 440, 330),
        start=180,
        end=360,
        fill=PELO,
    )
    dibujo.ellipse((285, 250, 330, 300), fill=PELO)
    dibujo.ellipse((390, 235, 430, 285), fill=PELO)

    # Cara sencilla
    dibujo.ellipse((325, 285, 337, 299), fill=TEXTO)
    dibujo.ellipse((383, 285, 395, 299), fill=TEXTO)
    dibujo.arc((340, 295, 380, 330), start=10, end=165, fill=TEXTO, width=4)

    # Brazo que sujeta el mástil
    dibujo.line((305, 455, 268, 520, 325, 555), fill=PIEL, width=28)
    dibujo.ellipse((312, 543, 340, 571), fill=PIEL)

    # Guitarra: mástil, cuerpo, cuerdas y trastes
    dibujo.line(
        (300, 490, 420, 610),
        fill=PELO,
        width=34,
    )
    dibujo.line(
        (300, 490, 420, 610),
        fill=MADERA_CLARA,
        width=22,
    )

    dibujo.ellipse(
        (355, 545, 535, 760),
        fill=MADERA,
        outline=PELO,
        width=7,
    )
    dibujo.ellipse(
        (385, 570, 505, 715),
        fill=MADERA_CLARA,
        outline=PELO,
        width=5,
    )
    dibujo.ellipse((420, 620, 468, 668), fill=PELO)
    dibujo.rounded_rectangle(
        (405, 700, 485, 716),
        radius=5,
        fill=PELO,
    )

    # Cuerdas
    for desplazamiento in (-8, -3, 3, 8):
        dibujo.line(
            (302 + desplazamiento, 490, 445 + desplazamiento, 708),
            fill=(245, 225, 190),
            width=2,
        )

    # Trastes
    for t in (0.25, 0.45, 0.65, 0.82):
        x = 300 + 120 * t
        y = 490 + 120 * t
        dibujo.line(
            (x - 12, y + 12, x + 12, y - 12),
            fill=PELO,
            width=3,
        )

    # Brazo que rasguea: se mueve arriba y abajo con la música
    entrada = min(1.0, max(0.0, segundo / 1.4))
    rasgueo = math.sin(segundo * math.tau * 1.6) * 18 if segundo > 1.4 else 0
    mano_y = 625 + rasgueo * entrada
    dibujo.line((418, 455, 460, mano_y), fill=PIEL, width=29)
    dibujo.ellipse((446, mano_y - 15, 478, mano_y + 15), fill=PIEL)

    # Entrada suave del personaje en los primeros instantes
    desplazamiento = int(max(0, 1.4 - segundo) / 1.4 * 90)
    imagen.paste(capa, (0, desplazamiento), capa)


def dibujar_tarjeta_texto(dibujo, texto, y, tamano):
    if not texto:
        return

    fuente = cargar_fuente(tamano, negrita=True)
    lineas = envolver_texto(texto, fuente, 560)
    alto_linea = tamano + 12
    alto = len(lineas) * alto_linea + 44
    arriba = y - alto // 2

    dibujo.rounded_rectangle(
        (42, arriba, ANCHO - 42, arriba + alto),
        radius=28,
        fill=(255, 255, 255),
        outline=AZUL,
        width=4,
    )

    for numero, linea in enumerate(lineas):
        caja = dibujo.textbbox((0, 0), linea, font=fuente)
        ancho = caja[2] - caja[0]
        x = (ANCHO - ancho) // 2
        dibujo.text(
            (x, arriba + 20 + numero * alto_linea),
            linea,
            font=fuente,
            fill=TEXTO,
        )


def crear_frame(datos, segundo):
    imagen = Image.new("RGB", (ANCHO, ALTO), FONDO)
    dibujo = ImageDraw.Draw(imagen)

    dibujo.rounded_rectangle(
        (28, 28, ANCHO - 28, ALTO - 28),
        radius=38,
        outline=AZUL,
        width=5,
    )

    dibujo.text(
        (ANCHO // 2, 105),
        datos["actividad"],
        font=cargar_fuente(48, negrita=True),
        fill=TEXTO,
        anchor="mm",
    )

    dibujar_personaje(imagen, segundo)
    dibujo = ImageDraw.Draw(imagen)

    # Unas pocas notas acompañan la escena, sin recargarla
    if 1.5 <= segundo < 13:
        fase = segundo * 2.4
        dibujar_nota(
            dibujo,
            175,
            410 + int(math.sin(fase) * 18),
            CORAL,
            0.85,
        )
        dibujar_nota(
            dibujo,
            545,
            500 + int(math.sin(fase + 1) * 20),
            AMARILLO,
            0.75,
        )

    if segundo < 10:
        dibujar_tarjeta_texto(
            dibujo,
            datos.get("mensaje_base", ""),
            1015,
            30,
        )
    elif segundo < 13:
        dibujar_tarjeta_texto(
            dibujo,
            datos.get("cta", ""),
            1015,
            30,
        )
    else:
        dibujo.text(
            (ANCHO // 2, 1000),
            "Enseñadivert",
            font=cargar_fuente(50, negrita=True),
            fill=TEXTO,
            anchor="mm",
        )
        dibujo.text(
            (ANCHO // 2, 1070),
            "www.ensenadivert.com",
            font=cargar_fuente(30),
            fill=TEXTO,
            anchor="mm",
        )

    return np.asarray(imagen)


def buscar_url_audio():
    if not README_AUDIO.exists():
        raise FileNotFoundError(
            f"No encuentro el archivo {README_AUDIO.relative_to(RAIZ)}."
        )

    contenido = README_AUDIO.read_text(encoding="utf-8")
    coincidencia = re.search(
        r"\]\((https?://[^)]+\.mp3(?:\?[^)]*)?)\)",
        contenido,
        flags=re.IGNORECASE,
    )

    if not coincidencia:
        raise ValueError(
            "No encuentro un enlace a un archivo MP3 en assets/audio/README.md."
        )

    return coincidencia.group(1)


def descargar_audio(destino):
    url = buscar_url_audio()
    solicitud = Request(
        url,
        headers={"User-Agent": "Ensenadivert-Reel-Generator"},
    )

    with urlopen(solicitud, timeout=90) as respuesta:
        contenido = respuesta.read()

    if not contenido:
        raise ValueError("El archivo de audio descargado está vacío.")

    destino.write_bytes(contenido)


def crear_video(datos, video_sin_audio):
    with imageio.get_writer(
        str(video_sin_audio),
        fps=FPS,
        codec="libx264",
        quality=8,
        macro_block_size=1,
    ) as escritor:
        for numero_frame in range(FPS * DURACION):
            segundo = numero_frame / FPS
            escritor.append_data(crear_frame(datos, segundo))


def anadir_audio(video_sin_audio, audio_mp3, video_final):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    comando = [
        ffmpeg,
        "-y",
        "-i",
        str(video_sin_audio),
        "-stream_loop",
        "-1",
        "-i",
        str(audio_mp3),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-af",
        f"atempo={VELOCIDAD_AUDIO},volume=0.85",
        "-t",
        str(DURACION),
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-movflags",
        "+faststart",
        str(video_final),
    ]

    resultado = subprocess.run(
        comando,
        capture_output=True,
        text=True,
    )

    if resultado.returncode != 0:
        detalle = resultado.stderr[-2500:]
        raise RuntimeError(f"FFmpeg no pudo añadir la música:\n{detalle}")


def main():
    if not PLAN.exists():
        print(
            "No encuentro el plan visual de Guitarra. "
            "Ejecuta primero el generador de Gemini.",
            file=sys.stderr,
        )
        return 1

    try:
        datos = json.loads(PLAN.read_text(encoding="utf-8"))
        CARPETA_VIDEOS.mkdir(parents=True, exist_ok=True)
        destino = CARPETA_VIDEOS / "guitarra.mp4"

        with tempfile.TemporaryDirectory() as temporal:
            carpeta_temporal = Path(temporal)
            video_sin_audio = carpeta_temporal / "guitarra_sin_audio.mp4"
            audio_mp3 = carpeta_temporal / "quinto_levanta.mp3"

            descargar_audio(audio_mp3)
            crear_video(datos, video_sin_audio)
            anadir_audio(video_sin_audio, audio_mp3, destino)

        print(f"Vídeo creado: {destino.relative_to(RAIZ)}")
        return 0

    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
