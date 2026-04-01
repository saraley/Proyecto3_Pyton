#Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().
def palabras_con_letra(palabras, letra):
    return list(filter(lambda palabra: palabra.startswith(letra), palabras))

print(palabras_con_letra(["hola", "mundo", "python", "programación"], "p"))
