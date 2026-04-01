#21.	Crea una función que calcule el cubo de un número dado mediante una función lambda.
def calcular_cubo(numero):
    return (lambda x: x ** 3)(numero)

print(calcular_cubo(3))
