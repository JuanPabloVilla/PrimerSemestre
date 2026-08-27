#Clase persona con atributos nombre y edad. agrega metodo saludar que imprima un saludo personalizado

class persona:
    def __init__(self,nombre,edad):
        self.nombre = nombre
        self.edad= edad
        
        
    def saludar(self):
        print(f"Hola, me llamo {self.nombre} y tengo {self.edad} años.")
        
persona1 = persona("Ana",30)
persona1.saludar()