#Crea una clase base vehiculo con atributo marca. Crea una clase coche que herede de vehiculo y tenga ademas el atributo modelo. Agrega un metodo descripcion que muestre ambos atributos

class vehiculo:
    def __init__(self,marca):
        self.marca = marca
        
class coche(vehiculo):
    def __init__(self, marca, modelo):
        super().__init__(marca)
        self.modelo = modelo
    
    def descripcion(self):
        print(f"Coche: {self.marca} {self.modelo}")
        
c = coche("Toyota","Corolla")
c.descripcion()