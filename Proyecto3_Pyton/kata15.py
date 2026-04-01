#Crea una función lambda que sume 3 a cada número de una lista dada. Usa la función map().
def sumar_tres_a_lista(lista):
    return list(map(lambda x: x + 3, lista))    
print(sumar_tres_a_lista([1, 2, 3, 4, 5]))
