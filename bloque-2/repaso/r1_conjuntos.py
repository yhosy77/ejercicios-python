visitantes = ["Ana", "Luis", "Ana", "Sara", "Luis", "Pedro"]

print(type({}))
print(type(set()))

conjunto = set()
for visitante in visitantes:
    conjunto.add(visitante)

print(len(conjunto))

if "Marta" in conjunto:
    print("Marta esta en el conjunto")
else:
    print("Marta no esta en el conjunto")

if "Sara" in conjunto:
    print("Sara esta en el conjunto")
else:
    print("Sara no esta en el conjunto")