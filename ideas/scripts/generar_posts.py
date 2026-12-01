import csv
import os

# =====================================================
# CONFIGURACIÓN
# =====================================================

WEB = "www.ensenadivert.com"
EMAIL = "info@ensenadivert.com"
TELEFONO = "652 364 017"

os.makedirs("publicaciones", exist_ok=True)
os.makedirs("guiones", exist_ok=True)
os.makedirs("storyboards", exist_ok=True)
os.makedirs("prompts", exist_ok=True)

COLUMNAS_REQUERIDAS = [
    "categoria",
    "actividad",
    "edad",
    "enfoque",
    "razon_practica",
    "valor_cultural",
    "mensaje_base",
    "cta"
]

ENFOQUES_VALIDOS = [
    "musical",
    "artistico",
    "cientifico",
    "educativo"
]

# =====================================================
# VALIDACIÓN CSV
# =====================================================

with open(
    "ideas/ideas.csv",
    encoding="utf-8"
) as archivo_csv:

    lector = csv.DictReader(archivo_csv)

    columnas_csv = lector.fieldnames or []

    faltantes = [
        columna
        for columna in COLUMNAS_REQUERIDAS
        if columna not in columnas_csv
    ]

    if faltantes:

        print("ERROR: faltan columnas obligatorias:")

        for columna in faltantes:
            print(f"- {columna}")

        raise SystemExit(1)

    contador = 0

    # =================================================
    # GENERACIÓN
    # =================================================

    for fila in lector:

        actividad = fila["actividad"].strip()

        enfoque = fila["enfoque"].strip().lower()

        if enfoque not in ENFOQUES_VALIDOS:

            print(
                f"ERROR: enfoque '{enfoque}' no válido en '{actividad}'"
            )

            raise SystemExit(1)

        slug = actividad.lower().replace(" ", "_")

        # =================================================
        # PUBLICACIÓN REDES
        # =================================================

        if enfoque == "musical":

            publicacion = f"""
{actividad.upper()}

La música sigue siendo una de las formas más accesibles de acercarse a la cultura.

{fila['razon_practica']} permite descubrir nuevas formas de escuchar, interpretar y disfrutar la música.

{fila['valor_cultural']} ayuda a mantener viva una parte importante de nuestro patrimonio cultural.

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}

{fila['cta']}

#Ensenadivert
#{actividad.replace(" ", "")}
#MusicaInfantil
"""

        elif enfoque == "artistico":

            publicacion = f"""
{actividad.upper()}

Las actividades artísticas siguen teniendo un papel importante en la infancia.

{fila['razon_practica']} permite acercarse a formas de expresión que continúan formando parte de nuestra cultura.

{fila['valor_cultural']} sigue siendo una herramienta valiosa para desarrollar creatividad e imaginación.

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}

{fila['cta']}

#Ensenadivert
#{actividad.replace(" ", "")}
#CulturaInfantil
"""

        elif enfoque == "cientifico":

            publicacion = f"""
{actividad.upper()}

La ciencia sigue siendo una herramienta fundamental para comprender el mundo que nos rodea.

{fila['razon_practica']} acerca conceptos científicos mediante experiencias prácticas y participativas.

{fila['valor_cultural']} ayuda a mantener viva la curiosidad por aprender.

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}

{fila['cta']}

#Ensenadivert
#{actividad.replace(" ", "")}
#CienciaDivertida
"""

        else:

            publicacion = f"""
{actividad.upper()}

Aprender con buenos hábitos sigue siendo una parte importante de la etapa escolar.

{fila['razon_practica']} ayuda a mejorar la organización y las rutinas de aprendizaje.

{fila['valor_cultural']} facilita aprovechar mejor cada etapa educativa.

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}

{fila['cta']}

#Ensenadivert
#{actividad.replace(" ", "")}
#EducacionInfantil
"""

        with open(
            f"publicaciones/{slug}.txt",
            "w",
            encoding="utf-8"
        ) as salida:

            salida.write(publicacion)

        # =================================================
        # GUION REEL
        # =================================================

        guion = f"""
TÍTULO:

{actividad}

DURACIÓN:

20-30 segundos

ESCENA 1

Primer plano relacionado con {actividad}

TEXTO:

{fila['mensaje_base']}

ESCENA 2

Participantes realizando la actividad

TEXTO:

{fila['razon_practica']}

ESCENA 3

Momento destacado o resultado

TEXTO:

{fila['valor_cultural']}

CIERRE

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}
"""

        with open(
            f"guiones/{slug}_reel.txt",
            "w",
            encoding="utf-8"
        ) as salida:

            salida.write(guion)

        # =================================================
        # STORYBOARD
        # =================================================

        storyboard = f"""
STORYBOARD

ACTIVIDAD:

{actividad}

IMAGEN 1

Presentación de la actividad.

IMAGEN 2

Participantes realizando la actividad.

IMAGEN 3

Detalle del aprendizaje o práctica.

IMAGEN 4

Resultado final.

IMAGEN 5

Pantalla final con contacto.

WEB:

{WEB}

TELÉFONO:

{TELEFONO}
"""

        with open(
            f"storyboards/{slug}_storyboard.txt",
            "w",
            encoding="utf-8"
        ) as salida:

            salida.write(storyboard)

        # =================================================
        # PROMPT IMAGEN IA
        # =================================================

        prompt_imagen = f"""
Actividad infantil de {actividad},
entorno educativo,
niños participando activamente,
ambiente positivo,
fotografía realista,
calidad profesional,
uso para redes sociales,
composición vertical,
colores naturales,
sin texto en la imagen.
"""

        with open(
            f"prompts/{slug}_imagen.txt",
            "w",
            encoding="utf-8"
        ) as salida:

            salida.write(prompt_imagen)

        # =================================================
        # PROMPT VIDEO IA
        # =================================================

        prompt_video = f"""
Vídeo vertical 9:16.

Actividad: {actividad}.

Mostrar participantes realizando la actividad.

Ambiente educativo y cultural.

Planos variados.

Estilo documental positivo.

Duración 20-30 segundos.

Finalizar mostrando:

{WEB}

{TELEFONO}
"""

        with open(
            f"prompts/{slug}_video.txt",
            "w",
            encoding="utf-8"
        ) as salida:

            salida.write(prompt_video)

        contador += 1

print("")
print(f"{contador} actividades procesadas.")
print("")
print("Publicaciones generadas.")
print("Guiones generados.")
print("Storyboards generados.")
print("Prompts IA generados.")
print("")
