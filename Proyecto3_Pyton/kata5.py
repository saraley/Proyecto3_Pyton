#5.	Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.
def calcular_estado_nota(lista_numeros, nota_aprobado=5):
    if not lista_numeros:
        raise ValueError("La lista de números no puede estar vacía.")
    media = sum(lista_numeros) / len(lista_numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)
print(calcular_estado_nota([6, 7, 8]))