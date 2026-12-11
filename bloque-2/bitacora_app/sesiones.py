from validaciones import pedir_numero

def registrar ():
    fecha = input("Ingrese la fecha de inicio que quieras registrar: ")
    minutos = pedir_numero("Ingresa los minutos de tu secion (solo numeros positivos): ")   
    tema = input("Ingresa el tema estudiado: ")
    with open("sesiones.txt","a",encoding="utf-8") as f:
        f.write(f"{fecha} | {minutos} | {tema}\n")

def ver_historial():
    try:
        contador = 1
        with open("sesiones.txt", "r", encoding="utf-8") as f:
            for linea in f:
                print(f"{contador}. {linea.strip()}")
                contador += 1
            if contador == 1:
                print("El archivo esta vacio, porfavor registra alguna sesion")
    except FileNotFoundError:
        print("Aún no has registrado sesiones")

def total_estudiado():
    try:
        contador = 1
        minutos_totales = 0
        with open("sesiones.txt","r", encoding="utf-8") as f:
            for linea in f:
                sesion = linea.split("|")
                minuto = int(sesion[1])
                minutos_totales += minuto
                contador += 1
            if contador == 1:
                print("El archivo esta vacio, porfavor registra alguna sesion")
                return
            horas_totales = minutos_totales // 60
            minutos_reales = minutos_totales % 60
            if horas_totales == 0:
                print(f"Total estudiado {minutos_reales} min")
            elif minutos_reales == 0:
                print(f"Total estudiado: {horas_totales} h")
            else:
                print(f"Total estudiado: {horas_totales} h {minutos_reales} min")
    except FileNotFoundError:
        print("Aún no has registrado sesiones")
                  