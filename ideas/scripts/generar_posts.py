import csv

with open("ideas/ideas.csv", encoding="utf-8") as f:
    lector = csv.DictReader(f)

    for fila in lector:
        print("TEMA:", fila["titulo"])
        print("POST:")
        print(f"¿Sabías que {fila['titulo'].lower()} puede ayudar al aprendizaje infantil?")
        print("-" * 40)
