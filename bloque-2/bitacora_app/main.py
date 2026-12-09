def pedir_numero (mensaje):
    while True:
        respuesta = input(mensaje)
        try:
            num_mensaje = int(respuesta)
            if num_mensaje > 0:
                return num_mensaje
            else:
                print("Escribe un numero valido")
        except ValueError:
            print("Escribe un numero valido")
                  
while True:
    opciones = input("Porfavor escribe cual opcion quieres '1' Registrar sesión, '2' Ver historial, '3' Total estudiado y '4' Para salir: ")
    match opciones:
        case "1":
            fecha = input("Ingrese la fecha de inicio que quieras registrar: ")
            minutos = pedir_numero("Ingresa los minutos de tu secion (solo numeros positivos): ")   
            tema = input("Ingresa el tema estudiado: ")
            with open("sesiones.txt","a",encoding="utf-8") as f:
                f.write(f"{fecha} | {minutos} | {tema}\n")
        case "2":
            print("proximamente")
        case "3":
            print("proximamente")
        case "4":
            break
        case _:
            print("Porfavor selecciona una opcion valida")