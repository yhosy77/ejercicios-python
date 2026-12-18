def calcular_venta(cantidad, precio):
    if cantidad < 0:
        raise ValueError ("La cantidad no puede ser negativa")
    elif precio <= 0:
        raise ValueError ("El precio no puede ser menor o igual a 0")
    return cantidad * precio

pruebas = [(3, 2500), (-1, 2500), (2, 0)]

for cantidad, precio in pruebas:
    try:
        venta = calcular_venta(cantidad, precio)
    except ValueError as e:
        print(f"El error es: {e}")
    else:
        print(venta)