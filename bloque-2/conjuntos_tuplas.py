calculo = ["Ana", "Luis", "Sara", "Pedro", "Ana"]
fisica  = ["Luis", "Marta", "Pedro", "Juan"]

calculo = set(calculo)
fisica = set(fisica)

print(calculo & fisica)
print(calculo | fisica)
print(calculo - fisica)
#La Ana repetida se elimina ya que los conjuntos no permiten tener elementos repetidos, ademas de que siempre arroja los estudaintes en ordenes aleatorios porque los conjuntos son no ordenados

def menor_mayor(tupla):
    menor = tupla[0]
    mayor = tupla[0]
    for valor in tupla: 
        if valor > mayor:
            mayor = valor
        if valor < menor:
            menor = valor
    return menor, mayor

print("menor, mayor =" ,menor_mayor([3.5, 4.2, 2.8, 4.8]))

print("menor, mayor =" ,menor_mayor([3.0, 4.0, 3.5]))

print("menor, mayor =" ,menor_mayor([2.0, 0.0, 3.0]))