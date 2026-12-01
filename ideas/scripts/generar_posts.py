import csv
import os

# Crear carpeta de salida
os.makedirs("publicaciones", exist_ok=True)

contador = 0

with open("ideas/ideas.csv", encoding="utf-8") as f:

    lector = csv.DictReader(f)

    for fila in lector:

        actividad = fila["actividad"]

        enfoque = fila["enfoque"]

        # Texto introductorio según el enfoque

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

        with open(nombre_archivo, "w", encoding="utf-8") as salida:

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

""")

        contador += 1

print(f"{contador} publicaciones generadas correctamente.")
