#Generador que devuelva numeros con saltos
'''
Crea un generador saltos(inicio, fin, paso) que devuelva numeros con ese rango
'''
def saltos(inicio, fin, paso):
    for i in range(inicio, fin, paso):
        yield i

for i in saltos(0,20,3):
    print(i)