#Generador numero pares
'''
Crea un generador de pares(n) que devuelva los numeros pares desde 0 hasta n
'''
def pares(n):
    for i in range(0,n+1,2):
        yield i

for num in pares(10):
    print(num)