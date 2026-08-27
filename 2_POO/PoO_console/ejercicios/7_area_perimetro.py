

#Crear una clase rectangulo con atributos base y altura. Agrega metodos de area y perimetro

class rectangulo:
    def __init__(self,base,altura):
        self.base = base
        self.altura = altura
        
    def area(self):
        return self.base * self.altura
    
    def perimetro(self):
        return 2 * (self.base + self.altura)
    
r = rectangulo(4,5)
print(f"Area: {r.area()}")
print(f"Perimetro: {r.perimetro()}")

