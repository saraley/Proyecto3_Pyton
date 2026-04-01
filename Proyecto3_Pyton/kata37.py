#Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.
hora = int(input("Introduce la hora (0-23): "))
if 6 <= hora < 12:
    print("Es de día.")
elif 12 <= hora < 18:
    print("Es de tarde.")
else:
    print("Es de noche.")
    