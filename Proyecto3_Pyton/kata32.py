#Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
def buscar_empleado(nombre_completo, empleados):
    for empleado in empleados:
        if empleado["nombre"] == nombre_completo:
            return empleado["puesto"]
    return "La persona no trabaja aquí."

empleados = [
    {"nombre": "Juan Pérez", "puesto": "Desarrollador"},
    {"nombre": "María López", "puesto": "Diseñadora"},
    {"nombre": "Carlos García", "puesto": "Gerente"}
]

print(buscar_empleado("Juan Pérez", empleados))  # Salida: Desarrollador
print(buscar_empleado("Ana Martínez", empleados))  # Salida: La persona no trabaja aquí.