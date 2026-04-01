#7.	Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().
def convertir_tuplas_a_strings(lista_tuplas):
    return list(map(lambda tupla: ''.join(map(str, tupla)), lista_tuplas))
print(convertir_tuplas_a_strings([(1, 2), (3, 4), (5, 6)]))
