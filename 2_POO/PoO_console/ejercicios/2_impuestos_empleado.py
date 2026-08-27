#Confeccionar una clase que represente un empleado, atributo nombre y sueldo, en el metodo _init_ CARGAR los atributos por teclado y luego en otro metodo imprimir sus datos y por ultimos uno que imprima un mensaje si debe pagar impuestos (si el sueldo supera a 3000)

class empleado():
    def __init__(self):
        self.nombre = input("El nombre del empleado es: ")
        self.sueldo = int(input("El sueldo del empleado es: "))
        
    def imprimir(self):
        print("El nombre del empleado es ", self.nombre, "el sueldo es ", self.sueldo)
        
    def pagarimpuestos(self):
        if (self.sueldo > 3000):
            print("El empleado debe pagar impuestos")
        else:
            print("El empleado no debe pagar impuestos")
                
emp = empleado()
emp.imprimir()
emp.pagarimpuestos()