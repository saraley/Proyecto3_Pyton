#Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().
from functools import reduce
def producto_total(lista):
    return reduce(lambda x, y: x * y, lista)
print(producto_total([1, 2, 3, 4, 5]))
