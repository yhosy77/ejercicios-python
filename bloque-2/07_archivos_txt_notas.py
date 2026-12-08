with open("07_notas.txt", "w",encoding="utf-8") as f:
    f.write("Aprendi Como moverme entre diccionarios y poder acceder a diccionarios anidados \n")
    f.write("Aprendi tambien sobre tuplas y conjuntos, acceder a valores, sacar informacion y las comparaciones con &, |, - \n")
    f.write("Por ultimo aprendi sobre como manipular desde pytho archivos tipo .txt")
with open("07_notas.txt", "r", encoding="utf-8") as f:
    print(f.read())
print("")
with open("07_notas.txt", "r", encoding="utf-8") as f:
    for linea in f:
        print(linea.strip())