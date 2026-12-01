import csv
import os

os.makedirs("publicaciones", exist_ok=True)

# Cargar emociones
emociones = {}

with open("ideas/emociones.csv", encoding="utf-8") as f:
    lector = csv.DictReader(f)

    for fila in lector:
        emociones[fila["emocion"]] = fila["hook"]

# Cargar beneficios
beneficios = {}

with open("ideas/beneficios.csv", encoding="utf-8") as f:
    lector = csv.DictReader(f)

    for fila in lector:
        beneficios[fila["beneficio"]] = fila["mensaje"]

# Generar publicaciones

with open("ideas/ideas.csv", encoding="utf-8") as f:

    lector = csv.DictReader(f)

    contador = 1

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

        nombre = f"publicaciones/post_{contador:03d}.txt"

        with open(nombre, "w", encoding="utf-8") as salida:

            salida.write(f"""
ACTIVIDAD:
{actividad}

HOOK:
{hook}

MENSAJE PRINCIPAL:
{fila['mensaje_base']}

BENEFICIO 1:
{beneficio_principal}

BENEFICIO 2:
{beneficio_secundario}

POST:

{hook}

{fila['mensaje_base']}

Además, esta actividad ayuda a:

✅ {beneficio_principal}

✅ {beneficio_secundario}

{fila['cta']}

#Ensenadivert
#{actividad.replace(" ", "")}
#AprenderJugando

""")

        contador += 1

print(f"{contador - 1} publicaciones generadas correctamente.")
