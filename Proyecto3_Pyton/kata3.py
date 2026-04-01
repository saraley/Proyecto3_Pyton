#3.	Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.

def palabras_con_palabra_objetivo(lista_palabras, palabra_objetivo):
    return list(filter(lambda palabra: palabra_objetivo in palabra, lista_palabras))
print(palabras_con_palabra_objetivo(["manzana", "banana", "cereza", "manzanilla"], "manza"))