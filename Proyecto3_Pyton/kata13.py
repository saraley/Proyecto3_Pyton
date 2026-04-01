#Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map().
def convertir_a_tuplas(caracteres):
    conjunto = set(caracteres)
    return list(map(lambda c: (c.upper(), c.lower()), conjunto))

print(convertir_a_tuplas("Hola"))
