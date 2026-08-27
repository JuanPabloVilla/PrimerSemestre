#Polimorfismo. Crea clase figura con metodo area() Crea cuadrado y triangulo con su implementacion.

class figura:
    def area(self):
        pass

class cuadrado(figura):
    def __init__(self,lado):
        self.lado = lado
    def area(self):
        return self.lado*2

class triangulo(figura):
    def __init__(self,base,altura):
        self.base = base
        self.altura=altura
    def area(self):
        return(self.base*self.altura/2)
    
figuras= [cuadrado(4), triangulo(3,6)]
for i in figuras:
    print(f"area: {i.area()}")