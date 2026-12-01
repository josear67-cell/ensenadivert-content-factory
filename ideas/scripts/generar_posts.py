import csv
import os

# =====================================================
# CONFIGURACIÓN
# =====================================================

WEB = "www.ensenadivert.com"
EMAIL = "info@ensenadivert.com"
TELEFONO = "652 364 017"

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
# PUBLICACIONES
# =====================================================

def generar_publicacion(fila):

    actividad = fila["actividad"]
    enfoque = fila["enfoque"]

    if enfoque == "musical":

        return f"""
{actividad.upper()}

La música sigue siendo una de las formas más accesibles de acercarse a la cultura.

{fila['razon_practica']} permite descubrir nuevas formas de escuchar, interpretar y disfrutar la música.

{fila['valor_cultural']} ayuda a mantener viva una parte importante de nuestro patrimonio cultural.

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#MusicaInfantil
"""

    elif enfoque == "artistico":

        return f"""
{actividad.upper()}

Las actividades artísticas siguen teniendo un papel importante en la infancia.

{fila['razon_practica']} permite acercarse a formas de expresión que continúan formando parte de nuestra cultura.

{fila['valor_cultural']} sigue siendo una forma valiosa de fomentar la creatividad y la participación.

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#CulturaInfantil
"""

    elif enfoque == "cientifico":

        return f"""
{actividad.upper()}

La ciencia sigue siendo una herramienta fundamental para comprender el mundo que nos rodea.

{fila['razon_practica']} acerca conceptos científicos mediante experiencias prácticas y participativas.

{fila['valor_cultural']} ayuda a mantener viva la curiosidad y el interés por aprender.

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#CienciaDivertida
"""

    elif enfoque == "educativo":

        return f"""
{actividad.upper()}

Aprender con buenos hábitos sigue siendo una parte importante de la etapa escolar.

{fila['razon_practica']} ayuda a mejorar la organización y las rutinas de aprendizaje.

{fila['valor_cultural']} facilita aprovechar mejor cada etapa educativa.

🌐 {WEB}
📧 {EMAIL}
📞 {TELEFONO}

{fila['cta']}.

#Ensenadivert
#{actividad.replace(" ", "")}
#EducacionInfantil
"""

    return ""


# =====================================================
# REELS
# =====================================================

def generar_reel(fila):

    enfoque = fila["enfoque"]
    actividad = fila["actividad"]

    if enfoque == "musical":
        hook = "¿Tu hijo ha probado alguna vez un instrumento musical?"

    elif enfoque == "artistico":
        hook = "Crear también es una forma de aprender."

    elif enfoque == "cientifico":
        hook = "Todo descubrimiento empieza con una pregunta."

    elif enfoque == "educativo":
        hook = "¿Qué hábitos ayudan realmente a aprender mejor?"

    else:
        hook = "¿Conocías esta actividad?"

    return f"""
HOOK:

{hook}

ESCENA 1:

Mostrar la actividad {actividad}.

ESCENA 2:

Mostrar a los participantes realizando la actividad.

ESCENA 3:

Mostrar una práctica, proyecto o resultado final.

MENSAJE:

{fila['mensaje_base']}

CTA:

{fila['cta']}

CONTACTO:

🌐 {WEB}

📧 {EMAIL}

📞 {TELEFONO}
"""


# =====================================================
# INTERACCIÓN
# =====================================================

def generar_interaccion(fila):

    enfoque = fila["enfoque"]

    if enfoque == "musical":

        return """
¿Tu hijo ha probado alguna vez un instrumento musical?

✅ Sí

✅ No

✅ Le gustaría hacerlo
"""

    elif enfoque == "artistico":

        return """
¿Qué actividad artística te gustaría ver más presente?

✅ Música

✅ Danza

✅ Dibujo

✅ Teatro
"""

    elif enfoque == "cientifico":

        return """
¿Qué despierta más curiosidad en los niños?

✅ Ciencia

✅ Tecnología

✅ Naturaleza

✅ Experimentos
"""

    elif enfoque == "educativo":

        return """
¿Qué consideras más importante durante la etapa escolar?

✅ Organización

✅ Comprensión

✅ Constancia

✅ Motivación
"""

    return """
¿Conocías esta actividad?

✅ Sí

✅ No
"""


# =====================================================
# CARTEL
# =====================================================

def generar_cartel(fila):

    return f"""
ACTIVIDAD:

{fila['actividad']}

MENSAJE:

{fila['mensaje_base']}

{fila['cta']}

CONTACTO:

🌐 {WEB}

📧 {EMAIL}

📞 {TELEFONO}
"""


# =====================================================
# LECTURA CSV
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
