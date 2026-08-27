#Generador con control externo usando next
'''
crea un generador cuenta_regresiva(n) que devuelva numeros desde n hasta 0
Muestra como controlarlo con nex
'''
def cuenta_regresiva(n):
    while n>=0:
        yield n
        n-=1

for i in cuenta_regresiva(5):
    print(i)
