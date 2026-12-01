import csv
import os

os.makedirs("publicaciones", exist_ok=True)

with open("ideas/ideas.csv", encoding="utf-8") as f:

    lector = csv.DictReader(f)

    contador = 1

    for fila in lector:

        nombre = f"publicaciones/post_{contador:03d}.txt"

        with open(nombre, "w", encoding="utf-8") as salida:

            salida.write(f"""
TEMA: {fila['titulo']}

HOOK:
¿Sabías que {fila['titulo'].lower()} puede ayudar al desarrollo infantil?

POST:
En Enseñadivert transformamos el aprendizaje en diversión mediante actividades creativas y participativas.

CTA:
Solicita información.

#Ensenadivert
#AprenderJugando
""")

        contador += 1

print("Posts generados correctamente")


            salida.write(texto)

print("Publicaciones creadas correctamente")
print("Publicaciones creadas correctamente")
