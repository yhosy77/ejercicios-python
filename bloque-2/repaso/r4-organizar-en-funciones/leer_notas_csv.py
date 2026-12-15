import csv

def leer_notas(ruta):
    lista_de_diccionarios = []
    with open(ruta, "r", encoding="utf-8", newline="") as f:
        for materia in csv.DictReader(f):
            materia["nota"] = float(materia["nota"])
            materia["creditos"] = int(materia["creditos"])
            lista_de_diccionarios.append(materia)
    return lista_de_diccionarios
