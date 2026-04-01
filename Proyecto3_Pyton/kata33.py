#Crea una función lambda que sume elementos correspondientes de dos listas dadas.
sumar_elementos = lambda lista1, lista2: [x + y for x, y in zip(lista1, lista2)]

print(sumar_elementos([1, 2, 3], [4, 5, 6]))  # Salida: [5, 7, 9]
