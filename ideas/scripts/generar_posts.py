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

with open("ideas/ideas.csv", encoding="utf-8") as archivo_csv:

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

    for fila in lector:

        actividad = fila["actividad"].strip()
        enfoque = fila["enfoque"].strip().lower()

        if enfoque not in ENFOQUES_VALIDOS:

            print(
                f"ERROR: enfoque '{enfoque}' no válido en '{actividad}'"
            )

            raise SystemExit(1)

        if enfoque == "musical":

            introduccion = (
                "Cada vez menos niños tienen contacto con instrumentos musicales."
            )

        elif enfoque == "artistico":

            introduccion = (
                "Las actividades artísticas siguen siendo una parte importante de nuestra cultura."
            )

        elif enfoque == "cientifico":

            introduccion = (
                "La curiosidad científica ayuda a comprender mejor el mundo que nos rodea."
            )

        elif enfoque == "educativo":

            introduccion = (
                "Aprender con seguridad y buenos hábitos sigue siendo fundamental durante la etapa escolar."
            )

        else:

            introduccion = ""

        nombre_archivo = (
            f"publicaciones/"
            f"{actividad.lower().replace(' ', '_')}.txt"
        )

        contenido = f"""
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

Mostrar un momento destacado de la actividad.

MENSAJE:

{fila['mensaje_base']}

VALOR:

{fila['valor_cultural']}

CTA:

{fila['cta']}

=========================================
PREGUNTA DE INTERACCIÓN
=========================================

¿Crees que actividades como {actividad} deberían tener más presencia entre los niños?

✅ Sí

✅ No

✅ Depende de la actividad

=========================================
IDEA PARA CARTEL
=========================================

ACTIVIDAD:

{actividad}

MENSAJE:

{fila['razon_practica']}.

{fila['valor_cultural']}.

{fila['cta']}.
"""

        with open(
            nombre_archivo,
            "w",
            encoding="utf-8"
        ) as salida:

            salida.write(contenido)

        contador += 1

print("")
print(f"{contador} publicaciones generadas correctamente.")
print("")
