#Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def primer_duplicado(lista):
    elementos_vistos = set()
    for elemento in lista:
        if elemento in elementos_vistos:
            return elemento
        elementos_vistos.add(elemento)
    return None

print(primer_duplicado([1, 2, 3, 4, 2, 5]))
print(primer_duplicado(['a', 'b', 'c', 'a', 'd']))
