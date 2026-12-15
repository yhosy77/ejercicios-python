from leer_notas_csv import leer_notas
from calcular_promedio_ponderado import calcular_promedio

def main():
    materias = leer_notas("notas.csv")
    for materia in materias:
        print(f"{materia["materia"]}: {materia["nota"]}")
    promedio_ponderado = calcular_promedio(materias)
    print(promedio_ponderado)


if __name__ == "__main__":
    main()