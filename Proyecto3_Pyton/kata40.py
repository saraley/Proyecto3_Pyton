#Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe:
#a. Solicitar al usuario el precio original de un artículo.
#b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
#c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
#d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
#e. Mostrar el precio final de la compra, considerando o no el descuento.
#f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones.

precio_original = float(input("Introduce el precio original del artículo: "))
tiene_cupon = input("¿Tiene un cupón de descuento? (sí/no): ").lower()

if tiene_cupon == "sí":
    cupon = float(input("Introduce el valor del cupón de descuento: "))
    if cupon > 0:
        precio_final = precio_original - cupon
        print(f"El precio final de la compra es: {precio_final}")
    else:
        print("El valor del cupón no es válido.")
else:
    print(f"El precio final de la compra es: {precio_original}")
    
