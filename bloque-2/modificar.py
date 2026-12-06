estudiante = {
    "nombre": "Ana", 
    "edad": 19, 
    "carrera": "Ingeniería"
}

estudiante ["promedio"] = 4.2
estudiante ["edad"] = 20
print(estudiante)

print(estudiante.pop("carrera"))
print(estudiante)

estudiante ["carrera"] = "Ingeniería"
del estudiante["carrera"]
print(estudiante)

print(estudiante.pop("carrera", "no estaba"))