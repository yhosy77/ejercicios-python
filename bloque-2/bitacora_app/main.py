from sesiones import registrar, ver_historial, total_estudiado

def main():
    while True:
        opciones = input("Porfavor escribe cual opcion quieres '1' Registrar sesión, '2' Ver historial, '3' Total estudiado y '4' Para salir: ")
        match opciones:
            case "1":
                registrar()
            case "2":
                ver_historial()
            case "3":
                total_estudiado()
            case "4":
                break
            case _:
                print("Porfavor selecciona una opcion valida")

if __name__ == "__main__":
    main()