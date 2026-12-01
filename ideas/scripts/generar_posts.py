import csv
import os

os.makedirs("publicaciones", exist_ok=True)

contador = 0

with open("ideas/ideas.csv", encoding="utf-8") as f:

    lector = csv.DictReader(f)

    for fila in lector:

        actividad = fila["actividad"]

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
PUBLICACIÓN
=========================================

{actividad.upper()}

Cada vez menos niños tienen contacto con actividades culturales como {actividad}.

{fila['razon_practica']} es una oportunidad para descubrir nuevas habilidades y experiencias.

{fila['valor_cultural']}.

{fila['mensaje_base']}

{fila['cta']}

#Ensenadivert
#{actividad.replace(" ", "")}
#CulturaInfantil

=========================================
GUION REEL / TIKTOK
=========================================

ESCENA 1:
Mostrar la actividad {actividad}.

ESCENA 2:
Mostrar a los participantes aprendiendo y disfrutando.

ESCENA 3:
Mostrar el resultado final de la actividad.

MENSAJE:
{fila['valor_cultural']}.

CTA:
{fila['cta']}

=========================================
PREGUNTA DE INTERACCIÓN
=========================================

¿Crees que las actividades culturales deberían tener más presencia entre los niños?

✅ Sí
✅ No
✅ Depende de la actividad

""")

        contador += 1

print(f"{contador} publicaciones generadas correctamente.")
