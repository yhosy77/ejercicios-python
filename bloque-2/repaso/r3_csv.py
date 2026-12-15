import csv

with open("r3_notas.csv", "r", encoding="utf-8", newline="") as f:
    creditos_totales = 0
    suma_ponderada = 0
    for fila in csv.DictReader(f):
        print(f"{fila["materia"]}: {fila["nota"]}")
        creditos_totales += int(fila["creditos"])
        suma_ponderada += float(fila["nota"]) * int(fila["creditos"])
promedio_ponderado = suma_ponderada / creditos_totales
print(f"Tu promedio ponderado es de: {round(promedio_ponderado,2)}")