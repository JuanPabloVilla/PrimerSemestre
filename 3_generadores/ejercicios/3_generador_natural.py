#Generado infinitio de numeros naturales
'''
Crea un generador naturales() que devuelva numeros naturales infinitamente
'''
def naturales():
    n=0
    while True:
        yield n
        n*=1
gen = naturales()
for i in range(5):
    print(next(gen))