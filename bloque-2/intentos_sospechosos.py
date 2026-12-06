intentos_fallidos = ["10.0.0.5", "10.0.0.8", "10.0.0.5", "192.168.1.2", "10.0.0.5", "10.0.0.8", "10.0.0.5"]
intentos_totales = {}

for intento in intentos_fallidos:
    if intento in intentos_totales:
        intentos_totales[intento] += 1
    else:
        intentos_totales[intento] = 1

UMBRAL = 3
for ip, fallos in intentos_totales.items():
    if fallos >= UMBRAL:
        print(f"{ip}: {fallos} fallos -> SOSPECHOSA")
    elif fallos == 1:
        print(f"{ip}: {fallos} fallo")
    else:
        print(f"{ip}: {fallos} fallos")