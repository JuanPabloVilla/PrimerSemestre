
#Implementar clase operacion. Se deben cargar dos valores enteros por telcado en el metodo _init_, calcular su suma, resta, multiplicaciones y division, cada una en un metodo, imprimir dichos resultados.

class operaciones():
    def __init__(self):
        self.n1 = int(input("El primero numero: "))
        self.n2 = int(input("El segundo numero: "))
        
    def suma(self):
        print("El resultado de la suma es: ", self.n1+self.n2)
    
    def resta(self):
        print("El resultado de la resta es: ", self.n1-self.n2)
    
    def multiplicacion(self):
        print("El resultado de la multiplicacion es: ", self.n1*self.n2)
    
    def division(self):
        print("El resultado de la division es: ", self.n1/self.n2)
    
def main():
    op=operaciones()
    op.suma()
    op.resta()
    op.multiplicacion()
    op.division()

main()