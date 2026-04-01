#4.	Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().
def diferencia_listas(lista1, lista2):
    return list(map(lambda x, y: x - y, lista1, lista2))
print(diferencia_listas([10, 20, 30], [1, 2, 3]))
