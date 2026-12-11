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