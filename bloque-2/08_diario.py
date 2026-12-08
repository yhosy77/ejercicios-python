Aprendizaje_diario = input("Escribe lo que estudiaste el dia de hoy: ")
contador = 0
with open("08_diario.txt","a",encoding="utf-8") as f:
    f.write(Aprendizaje_diario)
    f.write("\n")
with open("08_diario.txt","r",encoding="utf-8") as f:
    for linea in f:
        contador += 1
        print(f"{contador}. {linea.strip()}")