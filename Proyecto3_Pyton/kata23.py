#Concatena una lista de palabras. Usa la función reduce().
from functools import reduce
def concatenar_palabras(palabras):
    return reduce(lambda x, y: x + ' ' + y, palabras)
print(concatenar_palabras(["Hola", "mundo", "desde", "Python"]))
