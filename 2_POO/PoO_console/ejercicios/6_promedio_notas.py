
#Crea una clase estudiante con atrivutos nombre y notas(una lista) agrega un metodo promedio que calcule el promedio  de notas

class Estudiante:
    def __init__(self, nombre, notas):
        self.nombre = nombre
        self.notas = notas
        
    def promedio(self):
        return sum(self.notas)/len(self.notas)

estudiante = Estudiante("Carlos", [90,80,70])
print(f"Promedio de {estudiante.nombre}: {estudiante.promedio():.2f}") # :.2f sirve para redondear floats a dos cifras decimales
