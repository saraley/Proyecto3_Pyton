#Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.
#•	Reglas:
#0 - 69: insuficiente
#70 - 79: bien
#80 - 89: muy bien
#90 - 100: excelente
calificacion = int(input("Introduce la calificación numérica (0-100): "))
if 0 <= calificacion <= 69:
    print("insuficiente")
elif 70 <= calificacion <= 79:
    print("bien")
elif 80 <= calificacion <= 89:
    print("muy bien")
elif 90 <= calificacion <= 100:
    print("excelente")
else:
    print("Calificación fuera de rango. Por favor, introduce un valor entre 0 y 100.")
    