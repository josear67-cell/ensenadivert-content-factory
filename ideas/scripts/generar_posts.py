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
# GENERADORES DE TEXTO
# =====================================================

def generar_publicacion(fila):

    actividad = fila["actividad"]
    enfoque = fila["enfoque"]

    if enfoque == "musical":

        return f"""
{actividad.upper()}

La música sigue siendo una de las formas más accesibles de acercarse a la cultura.

{fila['razon_practica']} permite descubrir nuevas formas de escuchar, interpretar y disfrutar la música.

{fila['mensaje_base']}.

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#MusicaInfantil
"""

    elif enfoque == "artistico":

        return f"""
{actividad.upper()}

Las actividades artísticas siguen teniendo un lugar importante en la infancia.

{fila['razon_practica']} permite acercarse a formas de expresión que siguen formando parte de nuestra cultura.

{fila['mensaje_base']}.

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#CulturaInfantil
"""

    elif enfoque == "cientifico":

        return f"""
{actividad.upper()}

La curiosidad científica sigue siendo una herramienta fundamental para comprender el mundo.

{fila['razon_practica']} ayuda a descubrir la ciencia a través de experiencias prácticas.

{fila['mensaje_base']}.

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#CienciaDivertida
"""

    elif enfoque == "educativo":

        return f"""
{actividad.upper()}

Aprender con seguridad y buenos hábitos sigue siendo fundamental en la etapa escolar.

{fila['razon_practica']} ayuda a afrontar el aprendizaje diario con mayor organización y confianza.

{fila['mensaje_base']}.

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#EducacionInfantil
"""

    return ""


def generar_reel(fila):

    actividad = fila["actividad"]

    return f"""
HOOK:

¿Conocías esta actividad?

ESCENA 1:

Mostrar la actividad {actividad}.

ESCENA 2:

Mostrar a los participantes realizando la actividad.

ESCENA 3:

Mostrar una tarea, práctica o resultado final.

MENSAJE:

{fila['mensaje_base']}

CTA:

{fila['cta']}
"""


def generar_interaccion(fila):

    enfoque = fila["enfoque"]
    actividad = fila["actividad"]

    if enfoque == "musical":

        return f"""
¿Tu hijo ha probado alguna vez un instrumento musical?

✅ Sí

✅ No

✅ Le gustaría hacerlo
"""

    elif enfoque == "artistico":

        return f"""
¿Qué actividad artística te gustaría ver más a menudo?

✅ Música

✅ Danza

✅ Dibujo

✅ Teatro
"""

    elif enfoque == "cientifico":

        return f"""
¿Qué tema despierta más curiosidad en los niños?

✅ Ciencia

✅ Tecnología

✅ Naturaleza

✅ Experimentos
"""

    elif enfoque == "educativo":

        return f"""
¿Cuál consideras más importante durante la etapa escolar?

✅ Organización

✅ Comprensión

✅ Constancia

✅ Motivación
"""

    return f"""
¿Conocías la actividad {actividad}?

✅ Sí

✅ No
"""


def generar_cartel(fila):

    return f"""
ACTIVIDAD:

{fila['actividad']}

MENSAJE:

{fila['mensaje_base']}

{fila['cta']}
"""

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

{generar_publicacion(fila)}

=========================================
GUION REEL / TIKTOK
=========================================

{generar_reel(fila)}

=========================================
PREGUNTA DE INTERACCIÓN
=========================================

{generar_interaccion(fila)}

=========================================
IDEA PARA CARTEL
=========================================

{generar_cartel(fila)}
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
print("")
