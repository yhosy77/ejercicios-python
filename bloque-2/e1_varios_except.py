try:
    a = int(input("Digite un primer numero: "))
    b = int(input("Digite un segundo numero: "))
    resultado = a / b
except ValueError:
    print("Eso no es un número")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
else:
    print(resultado)
finally:
    print("Fin del cálculo")