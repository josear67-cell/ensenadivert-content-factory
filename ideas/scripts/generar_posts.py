import csv

with open("ideas/ideas.csv", encoding="utf-8") as f:
    lector = csv.DictReader(f)

    with open("publicaciones/publicaciones.txt", "w", encoding="utf-8") as salida:

        for fila in lector:

            texto = f"""
TEMA: {fila['titulo']}

¿Sabías que {fila['titulo'].lower()} ayuda a desarrollar la creatividad, la autonomía y el aprendizaje de los niños?

#Ensenadivert #AprenderJugando

------------------------------------------

"""

            salida.write(texto)

print("Publicaciones creadas correctamente")
print("Publicaciones creadas correctamente")
