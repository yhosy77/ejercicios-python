import csv

def leer_ventas(ruta):
    ventas = []
    filas_invalidas = 0
    with open(ruta,"r",encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f):
            if len(fila["fecha"]) < 10:
                filas_invalidas += 1
                continue
            elif len(fila["producto"]) < 1 or len(fila["categoria"]) < 1:
                filas_invalidas += 1
                continue
            try:
                if int(fila["cantidad"]) >= 0:
                    fila["cantidad"] = int(fila["cantidad"])
                else:
                    filas_invalidas += 1
                    continue
                if int(fila["precio_unitario"]) >= 1:
                    fila["precio_unitario"] = int(fila["precio_unitario"])
                else:
                    filas_invalidas += 1
                    continue
            except ValueError:
                filas_invalidas += 1
            else:
                ventas.append(fila)
    return (ventas, filas_invalidas)


def total_por_clave(ventas,clave):
    dinero_total = {}
    for venta in ventas:
        valor = venta["cantidad"] * venta["precio_unitario"]
        if venta[clave] in dinero_total:
            dinero_total[venta[clave]] += valor
        else:
            dinero_total[venta[clave]] = valor
    return dinero_total

def producto_estrella(totales):
    maximo = 0
    producto_maximo = None
    for producto,total in totales.items():
        if total > maximo:
            maximo = total
            producto_maximo = producto
    return (producto_maximo, maximo)


ventas, invalidas = leer_ventas("ventas.csv")
assert len(ventas) == 8
assert invalidas == 2
assert type(ventas[0]["cantidad"]) == int
print("leer_ventas funciona ✅")

por_producto = total_por_clave(ventas, "producto")
assert por_producto["Tinto"] == 22500
assert por_producto["Almuerzo"] == 24000
assert sum(por_producto.values()) == 80000

por_categoria = total_por_clave(ventas, "categoria")
assert por_categoria == {"Comida": 49500, "Bebida": 30500}
print("total_por_clave funciona ✅")

assert producto_estrella(por_producto) == ("Almuerzo", 24000)