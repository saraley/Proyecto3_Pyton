#Calcula la diferencia total en los valores de una lista. Usa la función reduce().
from functools import reduce
def diferencia_total(lista):
    return reduce(lambda x, y: x - y, lista)
print(diferencia_total([100, 20, 30, 10]))
