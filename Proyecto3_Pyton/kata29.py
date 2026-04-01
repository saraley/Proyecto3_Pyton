#Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.
def enmascarar_variable(variable):
    cadena = str(variable)
    if len(cadena) <= 4:
        return cadena
    return '#' * (len(cadena) - 4) + cadena[-4:]

print(enmascarar_variable(1234567890))  # Salida: ######7890