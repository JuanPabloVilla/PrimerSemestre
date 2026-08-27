#Generador de cuadros de una lista
'''
crea un generador cuadrados(lista) que devuelva el cuadrado de cada elemento
'''

def cuadrados(lista):
    for i in lista:
        yield i**2

for i in cuadrados([1,2,3,4]):
    print(i)