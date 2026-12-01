import csv
import os

# Crear carpeta de salida si no existe
os.makedirs("publicaciones", exist_ok=True)

# =========================
# CARGAR EMOCIONES
# =========================

emociones = {}

with open("ideas/emociones.csv", encoding="utf-8") as f:

    lector = csv.DictReader(f)

    for fila in lector:
        emociones[fila["emocion"]] = fila["hook"]

# =========================
# CARGAR BENEFICIOS
# =========================

beneficios = {}

with open("ideas/beneficios.csv", encoding="utf-8") as f:

    lector = csv.DictReader(f)

    for fila in lector:
        beneficios[fila["beneficio"]] = fila["mensaje"]

# =========================
# GENERAR CONTENIDOS
# =========================

contador = 1

with open("ideas/ideas.csv", encoding="utf-8") as f:

    lector = csv.DictReader(f)

    for fila in lector:

        actividad = fila["actividad"]

        beneficio_principal = beneficios.get(
            fila["beneficio_principal"],
            fila["beneficio_principal"]
        )

        beneficio_secundario = beneficios.get(
            fila["beneficio_secundario"],
            fila["beneficio_secundario"]
        )

        hook = emociones.get(
            fila["emocion"],
            fila["emocion"]
        )

        nombre_archivo = (
            f"publicaciones/"
            f"{actividad.lower().replace(' ', '_')}.txt"
        )

        with open(nombre_archivo, "w", encoding="utf-8") as salida:

            salida.write(f"""
=========================================
ACTIVIDAD
=========================================

{actividad}

=========================================
HOOK
=========================================

{hook}

=========================================
HISTORIA
=========================================

{fila['historia']}

=========================================
OBJECIÓN FRECUENTE
=========================================

{fila['objecion_padres']}

=========================================
RESPUESTA A LA OBJECIÓN
=========================================

{fila['respuesta_objecion']}

=========================================
PUBLICACIÓN INSTAGRAM / FACEBOOK
=========================================

{hook}

{fila['historia']}

Muchas familias piensan:

"{fila['objecion_padres']}"

Sin embargo:

{fila['respuesta_objecion']}

Además, esta actividad ayuda a:

✅ {beneficio_principal}

✅ {beneficio_secundario}

{fila['cta']}

#Ensenadivert
#{actividad.replace(" ", "")}
#AprenderJugando

=========================================
GUION REEL / TIKTOK
=========================================

HOOK:
{hook}

ESCENA 1:
Mostrar niños participando en {actividad}.

ESCENA 2:
Mostrar una experiencia de aprendizaje o superación.

ESCENA 3:
Mostrar resultados, sonrisa o logro conseguido.

MENSAJE:
{fila['mensaje_base']}

CTA:
{fila['cta']}

=========================================
PREGUNTA DE INTERACCIÓN
=========================================

¿Qué es lo más importante para ti al elegir una actividad extraescolar?

A) Que aprenda
B) Que se divierta
C) Que gane confianza
D) Que haga nuevos amigos

""")

        contador += 1

print(f"{contador - 1} contenidos generados correctamente.")
