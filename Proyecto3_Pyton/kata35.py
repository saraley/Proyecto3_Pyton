#Crea la clase UsuarioBanco
#•	Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente.
#•	Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
#•	Código a seguir:
#1.	Inicializar un usuario con nombre, saldo y un indicador (True o False) de cuenta corriente.
#2.	Implementar retirar_dinero para sustraer dinero del saldo, lanzando un error si no es posible.
#3.	Implementar transferir_dinero para transferir dinero desde otro usuario, lanzando un error en caso de fallo.
#4.	Implementar agregar_dinero para aumentar el saldo del usuario.
#•	Caso de uso:
#a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
#b. Agregar 20 unidades al saldo de Bob.
#c. Transferir 80 unidades de Bob a Alicia.
#d. Retirar 50 unidades del saldo de Alicia.
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene suficiente saldo para retirar {cantidad}.")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene suficiente saldo para transferir {cantidad}.")
        self.saldo -= cantidad
        otro_usuario.saldo += cantidad

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad
# Caso de uso
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)
bob.agregar_dinero(20)
try:
    bob.transferir_dinero(alicia, 80)
except ValueError as e:
    print(e)
try:
    alicia.retirar_dinero(50)
except ValueError as e:
    print(e)
print(f"Saldo de Alicia: {alicia.saldo}")  # Saldo esperado:
print(f"Saldo de Bob: {bob.saldo}")        # Saldo esperado:
# Saldo de Alicia: 100
# Saldo de Bob: -10