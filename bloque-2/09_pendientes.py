while True:
    solicitud = input("Escribe tus tareas pendientes para agregarlas a la lista o escribe 'ver' para ver tu lista. Para salir escribe 'salir': ")
    match solicitud:
        case "ver":
            try: 
                contador = 1
                with open("09_pendientes.txt","r",encoding="utf-8") as f:
                    for linea in f:
                        print(f"{contador}. {linea.strip()}")
                        contador += 1
            except FileNotFoundError:
                print("Todavía no tienes tareas")
        case "salir":
            break
        case _ :
            with open("09_pendientes.txt","a",encoding="utf-8") as f:
                f.write(solicitud)
                f.write("\n")
