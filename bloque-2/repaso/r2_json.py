import json

perfil = {
    "nombre": "Samuel", 
    "materias": ["Cálculo", "Física", "POO"], 
    "promedio": 4.1
}

with open("r2_perfil.json","w", encoding="utf-8") as f:
    json.dump(perfil, f, indent = 4, ensure_ascii=False)

with open("r2_perfil.json", "r", encoding="utf-8") as f:
    datos = json.load(f)

print(datos["nombre"])
print(datos["materias"][1])
print(len(datos["materias"]))

datos["promedio"] = 4.3
datos["materias"].append("Inglés 7")

with open("r2_perfil.json", "w", encoding="utf-8") as f:
    json.dump(datos, f, indent = 4, ensure_ascii=False)
