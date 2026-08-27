#Herencia crea clasees padre1 y padre2 con atributos. Crea hijo que herede de ambas y los muestre

class padre1:
    def __init__(self):
        self.atributo1 = "Atributos de padre1"

class padre2:
    def __init__(self):
        self.atributo2 = "Atributo de padre2"

class hijo(padre1,padre2):
    def __init__(self):
        padre1.__init__(self)
        padre2.__init__(self)

    def mostrar(self):
        print(self.atributo1)
        print(self.atributo2)

h = hijo()
h.mostrar()