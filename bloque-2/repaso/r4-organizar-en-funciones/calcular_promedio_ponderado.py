def calcular_promedio(materias):
    creditos_totales = 0
    nota_acumulada = 0
    for materia in materias:
        creditos_totales += materia["creditos"]
        nota_acumulada += materia["nota"] * materia["creditos"]
    return round(nota_acumulada / creditos_totales,2)