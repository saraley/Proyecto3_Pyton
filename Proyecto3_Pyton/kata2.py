#2.	Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().

def duplicar_numeros(lista):
    return list(map(lambda x: x * 2, lista))
print(duplicar_numeros([1, 2, 3, 4, 5]))
