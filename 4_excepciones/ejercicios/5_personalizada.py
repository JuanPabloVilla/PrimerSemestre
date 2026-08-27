#Excepcion personalizada
'''
crea una excepcion personalizada ErrorNegativo
y usala para lanzar un error si un numero es negativo
'''
class ErrorNegativo(Exception):
    pass

def validar_numero(n):
    if n <0:
        raise ErrorNegativo("No se permiten negativos")
    return n

try:
    print(validar_numero(5))
    print(validar_numero(-3))
except ErrorNegativo as e:
    print(e)
