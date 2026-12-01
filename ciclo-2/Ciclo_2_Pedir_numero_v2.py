def pedir_numero(texto):
    while True: 
        numero = input(texto)
        try:
            return int(numero)
        except ValueError:
            print("Porfavor seleciona un numero")

num1 = pedir_numero("Primer numero: ")
num2 = pedir_numero("Segundo numero: ")

print(num1 + num2)