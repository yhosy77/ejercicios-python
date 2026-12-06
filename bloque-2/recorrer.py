gastos = {
    "comida": 250000, 
    "transporte": 120000, 
    "fotocopias": 15000, 
    "salidas": 180000
}

for llave in gastos.keys():
    print(llave)
for valor in gastos.values():
    print(valor)

for llave, valor in gastos.items():
    print(llave, valor)

maximo = 0
categoria_final = None
total = 0
for categoria,dinero in gastos.items():
    if dinero > maximo:
        maximo = dinero
        categoria_final  = categoria
    total += dinero

print(f"El producto {categoria_final} tiene el gasto mas grande valiendo un total de: {maximo}")
print(f"El total gastado en el mes es de {total}")