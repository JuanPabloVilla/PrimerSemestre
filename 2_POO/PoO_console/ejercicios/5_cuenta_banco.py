#Clase cuenta bancaria con atributos titular y saldo. metodos depositar (monto) y retirar(monto) para modificar el saldo. Agrega un metodo mostrar_saldo para imprimir el saldo actual

class cuenta_bancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    def depositar(self, monto):
        self.saldo += monto
    def retirar(self,monto):
        if monto <= self.saldo:
            self.saldo -= monto
        else:
            print("Saldo insuficiente") 
    def mostrar_saldo(self):
        print(f"saldo de {self.titular}: {self.saldo}")

cuenta = cuenta_bancaria("Tomas",1000)
cuenta.depositar(500)
cuenta.retirar(200)
cuenta.mostrar_saldo()