#Encapsulamientos. Con atributos privados crea una clase CuentaBancaria con atributos __saldo(privado). Agrega  metodos para depositar, retirar y mostrar _saldo

class CuentaBancaria:
    def __init__(self,saldo_inicial):
        self.__saldo=saldo_inicial
    def despositar(self, cantidad):
        self.__saldo += cantidad
    def retirar(self, cantidad):
        if cantidad <= self.__saldo:
            self.__saldo -= cantidad
        else:
            print("Fondos Insuficientes")
    def mostrar_saldo(self):
        print(f"Saldo actual: {self.__saldo}")

c = CuentaBancaria(100)
c.despositar(50)
c.retirar(30)
c.mostrar_saldo()