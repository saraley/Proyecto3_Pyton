#Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().
def filtrar_enteros(lista):
    return list(filter(lambda x: isinstance(x, int), lista))

print(filtrar_enteros([1, "hola", 2, "mundo", 3, 4.5]))
