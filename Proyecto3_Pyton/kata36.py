#Crea una función llamada procesar_texto
#•	Procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras o eliminar_palabra.
#•	Código a seguir:
#1.	Crear una función contar_palabras que cuente el número de veces que aparece cada palabra en el texto y devuelva un diccionario.
#2.	Crear una función reemplazar_palabras para sustituir una palabra_original por una palabra_nueva en el texto y devolver el texto modificado.
#3.	Crear una función eliminar_palabra que elimine una palabra del texto y devuelva el texto sin ella.
#4.	Crear la función procesar_texto que reciba un texto, una opción ("contar", "reemplazar", "eliminar") y un número variable de argumentos según la opción elegida.
#•	Caso de uso:
#•	Verificar el funcionamiento completo de procesar_texto.
def contar_palabras(texto):
    palabras = texto.split()
    conteo = {}
    for palabra in palabras:
        palabra = palabra.lower()
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo
def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)
def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    palabras_filtradas = [p for p in palabras if p.lower() != palabra.lower()]
    return ' '.join(palabras_filtradas)
def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("Se requieren dos argumentos: palabra_original y palabra_nueva.")
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("Se requiere un argumento: palabra a eliminar.")
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError("Opción no válida. Usa 'contar', 'reemplazar' o 'eliminar'.")
# Caso de uso
texto_ejemplo = "Hola mundo hola Python mundo"
# Contar palabras
conteo = procesar_texto(texto_ejemplo, "contar")
print(conteo)  # Salida esperada: {'hola': 2, 'mundo': 2, 'python': 1}
# Reemplazar palabra
texto_reemplazado = procesar_texto(texto_ejemplo, "reemplazar", "mundo", "universo")
print(texto_reemplazado)  # Salida esperada: "Hola universo hola Python universo"
# Eliminar palabra
texto_eliminado = procesar_texto(texto_ejemplo, "eliminar", "hola")
print(texto_eliminado)  # Salida esperada: "mundo Python mundo"
# Salida esperada:
# {'hola': 2, 'mundo': 2, 'python': 1}
# Hola universo hola Python universo
