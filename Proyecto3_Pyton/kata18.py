#Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.
estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificación": 85},
    {"nombre": "Carlos", "edad": 22, "calificación": 92},
    {"nombre": "Elena", "edad": 21, "calificación": 95},
    {"nombre": "David", "edad": 23, "calificación": 88}
]

estudiantes_destacados = list(filter
                              
                              
    (lambda estudiante: estudiante["calificación"] >= 90, estudiantes))

print(estudiantes_destacados)
