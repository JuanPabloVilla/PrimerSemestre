#Una empresa necesita almacenar informacion de sus empleados
'''
Todos los empleados tienen:

nombre
salario

pero existen dos tipos:
empleado & administrativo

ademas tiene:
area de trabajo
empleado programador

el programa debe:

crear una clase padre llamada empleado

crear dos clases hijas:
administrativo 
programador
mostrar informacion de cada empleado
'''

class empleado:

    def __init__(self,nombre,salario):
        self.nombre=nombre
        self.salario=salario

    def mostrar_datos(self):
        print("nombre: ", self.nombre)
        print("nombre: ",self.salario)

class administrativo(empleado):
    def __init__(self, nombre, salario,area):
        super().__init__(nombre, salario)
        self.area=area
    def mostrar_administrativo(self):
        print("\n=== Empleado administrativo ===")
        self.mostrar_datos()
        print("Area: ", self.area)

class programador(empleado):
    def __init__(self, nombre, salario,lenguaje):
        super().__init__(nombre, salario)  
        self.lenguaje= lenguaje
    def mostrar_programador(self):
        print("\n===Empleado Programador ===")
        self.mostrar_datos()
        print("Lenguaje: ", self.lenguaje)
admin1 = administrativo("Carlos",2500000,"Recursos humanos")
progra1 = programador("Ana",4500000,"Python")
admin1.mostrar_administrativo()
progra1.mostrar_programador()