import csv
import json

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

def guardar_resumen_json(resumen,ruta):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(resumen,f,indent=4, ensure_ascii=False)

def escribir_reporte_txt(resumen, ruta):
    with open(ruta,"w", encoding="utf-8") as f:
        f.write("=== REPORTE CAFETERÍA ===\n")
        f.write(f"Días con ventas: {resumen["dias_con_ventas"]}\n")
        f.write(f"Filas descartadas: {resumen["filas_invalidas"]}\n")
        f.write(f"Total vendido: ${resumen["total_vendido"]}\n")
        nombre,total = resumen["producto_estrella"]
        f.write(f"Producto estrella: {nombre} (${total})\n")
        f.write("--- Por categoría ---\n")
        for categoria,valor in resumen["por_categoria"].items():
            f.write(f"{categoria}: ${valor}\n")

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

prueba = {"total": 80000, "por_categoria": por_categoria}
guardar_resumen_json(prueba, "prueba.json")
with open("prueba.json", "r", encoding="utf-8") as f:
    assert json.load(f) == prueba
print("guardar_resumen_json funciona ✅")

resumen_prueba = {
    "dias_con_ventas": 3,
    "filas_invalidas": 2,
    "total_vendido": 80000,
    "producto_estrella": ("Almuerzo", 24000),
    "por_categoria": {"Comida": 49500, "Bebida": 30500},
}
escribir_reporte_txt(resumen_prueba, "reporte_ventas.txt")

def main():
    ventas, invalidas = leer_ventas("ventas.csv")
    dinero_total_producto = total_por_clave(ventas,"producto")
    dinero_total_categoria = total_por_clave(ventas,"categoria")
    estrella = producto_estrella(dinero_total_producto)
    contar_dias = set()
    for venta in ventas:
        contar_dias.add(venta["fecha"])
    dias = len(contar_dias)
    total_vendido = sum(dinero_total_producto.values())
    resumen = {
        "dias_con_ventas": dias,
        "filas_invalidas": invalidas,
        "total_vendido": total_vendido,
        "por_producto": dinero_total_producto,
        "por_categoria": dinero_total_categoria,
        "producto_estrella": estrella
    }
    guardar_resumen_json(resumen, "resumen_ventas.json")
    escribir_reporte_txt(resumen, "reporte_ventas.txt")

if __name__ == "__main__":
    main()