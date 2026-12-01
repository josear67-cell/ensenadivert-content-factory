import csv

with open("ideas/ideas.csv", encoding="utf-8") as f:
    lector = csv.DictReader(f)

    with open("publicaciones.txt", "w", encoding="utf-8") as salida:

        for fila in lector:

            texto = f"""
TEMA: {fila['titulo']}

¿Sabías que {fila['titulo'].lower()} ayuda a desarrollar habilidades y creatividad en los niños?

#Ensenadivert #AprenderJugando

-----------------------------------
"""

            salida.write(texto)

print("Publicaciones creadas correctamente")
