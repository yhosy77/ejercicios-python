contrasenas_comunes = ["123456", "password", "123456789", "qwerty", "12345678","111111", "abc123", "contraseña", "iloveyou", "admin"]

def evaluar_contrasena(contrasena):
    puntaje = 0 
    sugerencias = []
    if contrasena.lower() in contrasenas_comunes:
        return ("Muy débil",["Es una contraseña comun, intenta con otra"])
    
    if len(contrasena) >= 8:
        puntaje += 1
        if len(contrasena) >= 12:
            puntaje += 1
        else:
            x = 12 - len(contrasena)
            sugerencias.append(f"Tu contraseña deberia tener {x} mas caracteres")
    else:
        y = 8 - len(contrasena)
        sugerencias.append(f"Tu contraseña deberia tener {y} mas caracteres")

    mayuscula = False
    minuscula = False
    digito = False
    simbolo = False
    for caracter in contrasena:
        if caracter.isupper():
            mayuscula = True
        if caracter.islower():
            minuscula = True
        if caracter.isdigit():
            digito = True
        if not caracter.isalnum():
            simbolo = True

    if mayuscula:
        puntaje += 1
    else:
        sugerencias.append("La contraseña deberia tener al menos una mayuscula")

    if minuscula:
        puntaje += 1
    else:
        sugerencias.append("La contraseña deberia tener al menos una minuscula")

    if digito:
        puntaje += 1
    else:
        sugerencias.append("La contraseña deberia tener al menos un dígito")

    if simbolo:
        puntaje += 1
    else:
        sugerencias.append("La contraseña deberia tener al menos un simbolo")

    repeticion = tiene_triple_repetido(contrasena)
    if repeticion:
        puntaje -= 1
        sugerencias.append("Evita repetir el mismo caracter 3 veces seguidas")

    if puntaje <= 2:
        nivel = "Débil"
    elif puntaje <= 4:
        nivel = "Media"
    else:
        nivel = "Fuerte"

    return (nivel, sugerencias)

def tiene_triple_repetido(contrasena_triple_repetido):
    repetido = 0
    for posision in range(len(contrasena_triple_repetido)-1):
        letra = contrasena_triple_repetido[posision]
        siguiente_letra = contrasena_triple_repetido[posision+1]
        if siguiente_letra.upper() == letra.upper():
            repetido += 1
        else:
            repetido = 0
        if repetido == 2:
            return True
    return False

def main():
    while True:
        contrasena = input("Digite su contraseña para combrobar su nivel o digita salir para salir del programa: ")
        match contrasena:
            case "salir":
                break
            case _:
                nivel,sugerencias = evaluar_contrasena(contrasena)
                print(f"Nivel: {nivel}")
                print("Sugerencias:")
                if len(sugerencias) == 0:
                    print("No hay sugerencias, tu contraseña es fuerte")
                else:
                    for sugerencia in sugerencias:
                        print(sugerencia)


assert tiene_triple_repetido("aaa") == True
assert tiene_triple_repetido("abc") == False
assert tiene_triple_repetido("xAaa1") == True
assert tiene_triple_repetido("ab111") == True
assert tiene_triple_repetido("aa") == False
assert tiene_triple_repetido("") == False

assert evaluar_contrasena("123456")[0] == "Muy débil"
assert evaluar_contrasena("hola")[0] == "Débil"
assert evaluar_contrasena("Bogota2026!")[0] == "Fuerte"
assert evaluar_contrasena("Bogotaaa26!")[0] == "Media"
assert evaluar_contrasena("Cafe#Sabana_2026")[1] == []
assert len(evaluar_contrasena("Bogotaaa26!")[1]) == 2
print("Todas las pruebas pasaron")

main()