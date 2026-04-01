#Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).
import math
def calcular_area(figura, datos):
    if figura == "rectangulo":
        largo, ancho = datos
        return largo * ancho
    elif figura == "circulo":
        radio, = datos
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        raise ValueError("Figura no reconocida")
print(calcular_area("rectangulo", (5, 10)))  # Salida: 50
print(calcular_area("circulo", (7,)))        # Salida: 153.93804002589985
print(calcular_area("triangulo", (4, 8)))    # Salida: 16.0
