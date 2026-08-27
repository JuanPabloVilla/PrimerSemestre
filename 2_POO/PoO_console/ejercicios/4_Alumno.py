#Implementar una clase llmaado alumno que tenga como atrivutos su nombre y su nota. Definir los metodos para inicializar sus atributos, imprimirlos y mostrar un mensaje si esta regular (nota mayor o igual a 4) DEfinir dos objetos de la clase alumno

class alumno():
    def __init__(self):
        self.nombre = input("El nombre del alumno es: ")
        self.nota = int(input("La nota del alumno es: "))
    def imprimir(self):
        print("El nombre del alumno es: ", self.nombre, " la nota del alumno es: ", self.nota)
    def regular(self):
        if (self.nota >= 4):
            print("El alumno esta regular")
        else:
            print("El alumno no esta regular")
def main():
    alum = alumno()
    alum.imprimir()
    alum.regular()
    
main()