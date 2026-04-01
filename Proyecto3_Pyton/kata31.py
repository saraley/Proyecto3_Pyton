#Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.
def buscar_nombre():
    nombres = input("Ingrese una lista de nombres separados por comas: ").split(",")
    nombre_buscado = input("Ingrese el nombre a buscar: ")
    if nombre_buscado in nombres:
        print(f"El nombre {nombre_buscado} fue encontrado.")
    else:
        raise ValueError("Nombre no encontrado.")

buscar_nombre()

