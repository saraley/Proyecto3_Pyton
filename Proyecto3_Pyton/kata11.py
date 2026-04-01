#Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
def validar_edad(edad):
    if not edad.isdigit():
        raise ValueError("La edad debe ser un número entero.")
    edad = int(edad)
    if edad < 0 or edad > 120:
        raise ValueError("La edad debe estar entre 0 y 120.")
    return edad

try:
    entrada = input("Introduce tu edad: ")
    print(f"Tu edad es: {validar_edad(entrada)}")
except ValueError as e:
    print(e)
    print("Por favor, introduce una edad válida.")