#Crea dos clases A y B con metodo saludo(). Crea una clase C que herede de ambas y llame a saludo() de ambas.

class A:
    def saludo(self):
        print("Hola desde A")

class B:
    def saludo(self):
        print("Hola desde B")

class C(A, B):
    def saludfo(self):
        A.saludo(self)
        B.saludo(self)

obj=C()
obj.saludo()