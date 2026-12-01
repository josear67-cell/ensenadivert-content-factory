import csv
import os

# =====================================================
# CONFIGURACIÓN
# =====================================================

os.makedirs("publicaciones", exist_ok=True)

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
# CARGA CSV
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

        print("")
        print("ERROR DE ESTRUCTURA CSV")
        print("Faltan columnas obligatorias:")
        print("")

        for columna in faltantes:
            print(f"- {columna}")

        raise SystemExit(1)

    contador = 0

    # =================================================
    # GENERACIÓN DE CONTENIDOS
    # =================================================

    for fila in lector:

        actividad = fila["actividad"].strip()
        enfoque = fila["enfoque"].strip().lower()

        if enfoque not in ENFOQUES_VALIDOS:

            print("")
            print("ERROR DE VALIDACIÓN")
            print("")
            print(
                f"Actividad: {actividad}"
            )
            print(
                f"Enfoque no válido: {enfoque}"
            )
            print("")
            print(
                "Valores permitidos:"
            )

            for valor in ENFOQUES_VALIDOS:
                print(f"- {valor}")

            raise SystemExit(1)

        # =============================================
        # INTRODUCCIÓN SEGÚN ENFOQUE
        # =============================================

        if enfoque == "musical":

            introduccion = (
                "Cada vez menos niños tienen contacto "
                "con instrumentos musicales."
            )

        elif enfoque == "artistico":

            introduccion = (
                "Las actividades artísticas siguen "
                "siendo una parte importante de "
                "nuestra cultura."
            )

        elif enfoque == "cientifico":

            introduccion = (
                "La curiosidad científica ayuda a "
                "comprender mejor el mundo que "
                "nos rodea."
            )

        elif enfoque == "educativo":

            introduccion = (
                "Aprender con seguridad y buenos "
                "hábitos sigue siendo fundamental "
                "durante la etapa escolar."
            )

        else:

            introduccion = ""

        # =============================================
        # NOMBRE DE ARCHIVO
        # =============================================

        nombre_archivo = (
            f"publicaciones/"
            f"{actividad.lower().replace(' ', '_')}.txt"
        )

        # =============================================
        # ESCRITURA
        # =============================================

        with open(
            nombre_archivo,
            "w",
            encoding="utf-8"
        ) as salida:

            salida.write(f"""
=========================================
ACTIVIDAD
=========================================

{actividad}

=========================================
ENFOQUE
=========================================

{enfoque}

=========================================
RAZÓN PRÁCTICA
=========================================

{fila['razon_practica']}

=========================================
VALOR CULTURAL
=========================================

{fila['valor_cultural']}

=========================================
MENSAJE PRINCIPAL
=========================================

{fila['mensaje_base']}

=========================================
PUBLICACIÓN INSTAGRAM / FACEBOOK
=========================================

{actividad.upper()}

{introduccion}

{fila['razon_practica']}.

{fila['valor_cultural']}.

{fila['mensaje_base']}.

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#CulturaInfantil

=========================================
GUION REEL / TIKTOK
=========================================

HOOK:

¿Conocías esta actividad?

ESCENA 1:

Mostrar la actividad {actividad}.

ESCENA 2:

Mostrar a los participantes aprendiendo y disfrutando.

ESCENA 3:

Mostrar un momento destacado de la actividad.")
