#Polimorfismo. Crea clase animal con el metodo hablar(). Crea perro y fato con su version de hablar(). usa polimorfismo para llamarlo

class animal:
    def hablar(self):
        pass 
class perro(animal):
    def hablar(self):
        print("Guau")
class gato(animal):
    def hablar(self):
        print("Miaw")
animales= [perro(),gato()]
for i in animales:
    i.hablar()
    